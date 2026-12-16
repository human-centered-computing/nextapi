#!/usr/bin/env python3
"""A loopback-only, read-only companion to the NextAPI developer catalog."""

import argparse
import http.client
import json
import re
import stat
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOOPBACK = "127.0.0.1"
PORT = 8794
PROXY_HOST = "nextlife.localhost"
PROBES = {
    "/api/probes/nextai": "/api/nextai/gateway/v1/providers",
    "/api/probes/nextai-health": "/api/nextai/health",
    "/api/probes/nextshield": "/api/nextshield/health",
}
FILES = {
    "/": (HERE / "index.html", "text/html; charset=utf-8"),
    "/app.js": (HERE / "app.js", "text/javascript; charset=utf-8"),
    "/app.css": (HERE / "app.css", "text/css; charset=utf-8"),
    "/docs/nextai.md": (ROOT / "docs/nextai.md", "text/plain; charset=utf-8"),
    "/docs/nextshield.md": (ROOT / "docs/nextshield.md", "text/plain; charset=utf-8"),
    "/openapi/nextai-gateway.json": (ROOT / "openapi/nextai-gateway.json", "application/json"),
}
FIXTURES = {
    "/api/examples/nextai": {
        "provenance": "SYNTHETIC_EXAMPLE",
        "contract": "NextAI gateway v1",
        "operation": "POST /api/nextai/gateway/v1/providers/{id}/generate",
        "sent": False,
        "request": {"module": "NextAI", "purpose": "Synthetic connectivity example",
                    "dataClassification": "PUBLIC", "text": "What is 2 + 3?", "maxOutputTokens": 16},
        "illustration": "5. Example only; no provider or model was called.",
    },
    "/api/examples/nextshield": {
        "provenance": "SYNTHETIC_DRAFT_EXAMPLE",
        "contract": "NextShield integration draft",
        "sent": False,
        "scenario": "A protected request cannot be processed by Shield",
        "request": {"text": "Synthetic workshop starts at ten.", "mode": "normal"},
        "proposedOutcome": {"httpStatus": 503, "code": "SHIELD_UNAVAILABLE",
                            "message": "NextShield is unavailable. Your request was not sent."},
    },
}


def live_probe(path):
    # No URL input, DNS, credentials, browser headers, redirects, response body,
    # or request body; only exact read-only routes against one loopback gateway.
    result = {"provenance": "LIVE_LOCAL_HTTP", "method": "GET",
              "target": "http://" + PROXY_HOST + path,
              "status": None, "authenticated": False}
    peer = http.client.HTTPConnection(LOOPBACK, 80, timeout=2)
    try:
        peer.request("GET", path, headers={"Host": PROXY_HOST, "Accept": "application/json",
                                           "Connection": "close"})
        response = peer.getresponse()
        result["status"] = response.status
        result["jsonContentType"] = (
            (response.getheader("Content-Type") or "").split(";", 1)[0].strip().lower()
            == "application/json"
        )
        response.close()
        status = response.status
        if status in (401, 403):
            result["outcome"] = "AUTH_REQUIRED"
        elif status == 503:
            result["outcome"] = "UNAVAILABLE"
        elif 300 <= status < 400:
            result["outcome"] = "REDIRECT_NOT_FOLLOWED"
        elif status == 200 and result["jsonContentType"]:
            result["outcome"] = "JSON_RESPONSE_OBSERVED"
        else:
            result["outcome"] = "UNEXPECTED_RESPONSE"
    except (OSError, http.client.HTTPException):
        result["outcome"] = "LOCAL_GATEWAY_UNREACHABLE"
    finally:
        peer.close()
    return result


def load_shield_evidence(path):
    # Optional operator-selected, bounded, normalized receipt, never raw response material.
    if path is None:
        return {"provenance": "ISOLATED_SHIELD_TEST_RECEIPT", "outcome": "NOT_ATTACHED"}
    meta = path.lstat()
    if not stat.S_ISREG(meta.st_mode) or meta.st_size > 4096:
        raise ValueError("not a bounded regular receipt")
    with path.open("rb") as source:
        payload = source.read(4097)
    if len(payload) > 4096:
        raise ValueError("receipt too large")
    source = json.loads(payload)
    if (not isinstance(source, dict) or source.get("result") != "pass"
            or source.get("source") != "canonical nextshield"
            or source.get("network") != "none" or source.get("hostPorts") != 0
            or source.get("testContainerRemoved") is not True
            or source.get("fixtureRemoved") is not True):
        raise ValueError("receipt does not confirm isolated completed test")
    checks = {"health": {"exactClient": 200, "noClient": "TLS rejection", "wrongTrustedClient": 403},
              "mask": {"normal": "verified", "strict": "verified"},
              "restore": {"matchingReceipt": "verified", "missingMask": 422}}
    for group, expected in checks.items():
        actual = source.get(group)
        if not isinstance(actual, dict) or any(actual.get(k) != v for k, v in expected.items()):
            raise ValueError("receipt contract proof is incomplete")
    revision = source.get("revision")
    if not isinstance(revision, str) or not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("invalid revision")
    timestamp = source.get("createdAt")
    if not isinstance(timestamp, str) or len(timestamp) > 48:
        raise ValueError("invalid timestamp")
    when = datetime.fromisoformat(timestamp)
    if when.tzinfo is None:
        raise ValueError("receipt needs an offset")
    return {"provenance": "ISOLATED_SHIELD_TEST_RECEIPT", "outcome": "COMPLETED_TEST_NOT_PORTAL",
            "revision": revision, "checkedAt": when.isoformat(), "hostPorts": 0, "network": "none",
            "realApiChecks": checks}


MODULES = (
    "NextLife", "NextDesign", "NextID", "NextRole", "NextLog", "NextSupport",
    "NextVoice", "NextOrg", "NextProject", "NextResult", "NextAI", "NextShield",
    "NextDeveloper", "NextHuman", "NextContribution", "NextLedger", "NextNotify",
    "NextStorage", "NextVote", "NextAgora",
)
MODULE_GET = {
    "nextlife": "/api/nextlife/health",
    "nextdesign": "/api/nextdesign/theme",
    "nextid": "/id/realms/nextlife/.well-known/openid-configuration",
    "nextlog": "/api/nextlog/audit-events",
    "nextsupport": "/api/nextsupport/health",
    "nextvoice": "/api/nextvoice/feedback",
    "nextorg": "/api/nextorg/units",
    "nextproject": "/api/nextproject/projects",
    "nextresult": "/api/nextresult/summary",
    "nextai": PROBES["/api/probes/nextai"],
    "nextshield": PROBES["/api/probes/nextshield"],
    "nextcontribution": "/api/nextcontribution/status",
    "nextnotify": "/api/nextnotify/health",
}
MODULE_STATE = {"running", "stopped", "not-installed", "unknown"}


def bounded_read(path, limit):
    meta = path.lstat()
    if not stat.S_ISREG(meta.st_mode) or meta.st_size > limit:
        raise ValueError("not a bounded regular evidence file")
    with path.open("rb") as source:
        payload = source.read(limit + 1)
    if len(payload) > limit:
        raise ValueError("evidence too large")
    return payload


def load_module_preflight(path):
    if path is None:
        return {"provenance": "LOCALHOST_READ_ONLY_PREFLIGHT", "outcome": "NOT_ATTACHED"}
    data = json.loads(bounded_read(path, 64 * 1024))
    if not isinstance(data, dict) or data.get("provenance") != "LOCALHOST_READ_ONLY_PREFLIGHT":
        raise ValueError("incorrect preflight provenance")
    timestamp = data.get("checkedAt")
    if not isinstance(timestamp, str) or len(timestamp) > 48:
        raise ValueError("invalid preflight timestamp")
    checked = datetime.fromisoformat(timestamp)
    if checked.tzinfo is None:
        raise ValueError("preflight timestamp needs an offset")
    items = data.get("modules")
    if not isinstance(items, list) or len(items) != len(MODULES) or not all(isinstance(x, dict) for x in items):
        raise ValueError("preflight needs exactly 20 rows")
    by_id = {x.get("id"): x for x in items if isinstance(x.get("id"), str)}
    if set(by_id) != {name.lower() for name in MODULES}:
        raise ValueError("unexpected preflight module IDs")
    normalized = []
    for name in MODULES:
        key = name.lower()
        row = by_id[key]
        state, http = row.get("dockerState"), row.get("liveHttp")
        if not isinstance(state, str) or state not in MODULE_STATE or not isinstance(http, dict):
            raise ValueError("invalid preflight row")
        path = MODULE_GET.get(key)
        status = http.get("status")
        result = {"name": name, "dockerState": state}
        if path is None:
            if http.get("attempted") is not False:
                raise ValueError("unapproved probe route")
            result["outcome"] = "DOCKER_ONLY"
        else:
            if (http.get("attempted") is not True or http.get("method") != "GET" or http.get("path") != path
                    or (status is not None and (type(status) is not int or not 100 <= status <= 599))):
                raise ValueError("invalid preflight HTTP observation")
            if status in (401, 403):
                outcome = "AUTH_REQUIRED"
            elif status in (502, 503, 504):
                outcome = "UNAVAILABLE"
            elif status is None:
                outcome = "NO_HTTP_RESPONSE"
            elif status == 200 and http.get("jsonMetadata") is True:
                outcome = "HTTP_JSON_RESPONSE_ONLY"
            else:
                outcome = "OTHER_HTTP_METADATA"
            result.update(method="GET", path=path, status=status, outcome=outcome)
        normalized.append(result)
    return {"provenance": "LOCALHOST_READ_ONLY_PREFLIGHT", "outcome": "RECORDED_METADATA_ONLY",
            "checkedAt": checked.isoformat(), "dockerVerified": data.get("dockerVerified") is True,
            "modules": normalized}


def load_gemini_evidence(path):
    if path is None:
        return {"provenance": "ISOLATED_NEXTAI_LIVE_TEST_RECEIPT", "outcome": "NOT_ATTACHED"}
    rows = bounded_read(path, 2 * 1024 * 1024).decode("utf-8").splitlines()
    markers = (
        "PASS provider=antigravity-verified-fixed-arithmetic-12",
        "[INFO] Tests run: 49, Failures: 0, Errors: 0, Skipped: 0",
        "PASS real GatewayService + ModelAdapters + Java mTLS + authenticated loopback arithmetic bridge; see provider marker above.",
    )
    if not all(marker in rows for marker in markers):
        raise ValueError("receipt missing real provider, joint path or passing test markers")
    # Emit only fixed, known values; never return any log line or provider response body.
    return {"provenance": "ISOLATED_NEXTAI_LIVE_TEST_RECEIPT", "outcome": "COMPLETED_TEST_NOT_PORTAL",
            "nextaiRequest": "7 + 5 sonucunu rakam olarak yaz", "result": "12",
            "provider": "Gemini via authenticated local Antigravity",
            "workflow": ["NextAI GatewayService", "Java NextShield mTLS", "authenticated local Antigravity"],
            "testsPassed": 49, "activePortalRoute": False, "rerunFromBrowser": False}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *args):
        pass  # Never retain URLs, cookies, identities, or payloads.

    def respond(self, status, mime, body):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'self'; style-src 'self'; "
                         "connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def respond_json(self, status, obj):
        self.respond(status, "application/json; charset=utf-8",
                     json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def allowed(self):
        port = self.server.server_address[1]
        origins = self.headers.get_all("Origin", [])
        fetch_site = self.headers.get("Sec-Fetch-Site", "none")
        # Links from another app/site can navigate to inert docs or the homepage.
        # Live/synthetic API requests still cannot be driven by another origin.
        allow_fetch = (
            fetch_site in ("none", "same-origin") or (self.path in FILES and not origins)
        )
        return (self.headers.get_all("Host", []) == [f"{LOOPBACK}:{port}"]
                and origins in ([], [f"http://{LOOPBACK}:{port}"])
                and allow_fetch
                and not self.headers.get_all("Transfer-Encoding")
                and self.headers.get_all("Content-Length", []) in ([], ["0"]))

    def do_GET(self):
        if not self.allowed():
            return self.respond_json(403, {"error": "LOOPBACK_ONLY"})
        if self.path in FILES:
            path, mime = FILES[self.path]
            return self.respond(200, mime, path.read_bytes())
        if self.path in FIXTURES:
            return self.respond_json(200, FIXTURES[self.path])
        if self.path in PROBES:
            return self.respond_json(200, live_probe(PROBES[self.path]))
        if self.path == "/api/evidence/nextshield":
            return self.respond_json(200, self.server.shield_evidence)
        if self.path == "/api/evidence/nextai-gemini":
            return self.respond_json(200, self.server.gemini_evidence)
        if self.path == "/api/evidence/modules":
            return self.respond_json(200, self.server.module_preflight)
        return self.respond_json(404, {"error": "UNKNOWN_FIXED_ROUTE"})

    def method_denied(self):
        return self.respond_json(405, {"error": "READ_ONLY_LAB"})

    do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = do_HEAD = method_denied


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=PORT)
    parser.add_argument("--shield-evidence", type=Path, help="optional completed isolated Java test receipt")
    parser.add_argument("--module-preflight", type=Path, help="optional recorded 20-module status evidence")
    parser.add_argument("--gemini-evidence", type=Path, help="optional completed fixed arithmetic evidence")
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error("port must be 1024–65535")
    try:
        evidence = load_shield_evidence(args.shield_evidence)
        modules = load_module_preflight(args.module_preflight)
        gemini = load_gemini_evidence(args.gemini_evidence)
    except (OSError, ValueError) as exc:
        parser.error("could not validate optional local receipt: " + str(exc))
    with ThreadingHTTPServer((LOOPBACK, args.port), Handler) as srv:
        srv.shield_evidence = evidence
        srv.module_preflight = modules
        srv.gemini_evidence = gemini
        print(f"NextAPI local developer lab: http://{LOOPBACK}:{args.port}/", flush=True)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
