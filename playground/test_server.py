import io
import json
import stat
import unittest
from unittest.mock import MagicMock, patch

import server


class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.response = self.connection.getresponse.return_value
        self.response.getheader.return_value = "application/json; charset=utf-8"

    def check(self, status, outcome):
        self.response.status = status
        with patch("server.http.client.HTTPConnection", return_value=self.connection) as connect:
            result = server.live_probe(server.PROBES["/api/probes/nextai"])
        connect.assert_called_once_with("127.0.0.1", 80, timeout=2)
        self.connection.request.assert_called_once_with(
            "GET", "/api/nextai/gateway/v1/providers",
            headers={"Host": "nextlife.localhost", "Accept": "application/json", "Connection": "close"}
        )
        self.response.read.assert_not_called()
        self.response.close.assert_called_once()
        self.connection.close.assert_called_once()
        self.assertEqual(result["status"], status)
        self.assertEqual(result["outcome"], outcome)
        self.assertFalse(result["authenticated"])

    def test_auth_does_not_claim_provider_health(self):
        self.check(401, "AUTH_REQUIRED")

    def test_service_unavailable_does_not_claim_masking(self):
        self.check(503, "UNAVAILABLE")

    def test_redirect_is_not_followed(self):
        self.check(302, "REDIRECT_NOT_FOLLOWED")

    def test_success_is_only_json_metadata(self):
        self.check(200, "JSON_RESPONSE_OBSERVED")

    def test_no_local_gateway(self):
        self.connection.getresponse.side_effect = TimeoutError("synthetic")
        with patch("server.http.client.HTTPConnection", return_value=self.connection):
            result = server.live_probe(server.PROBES["/api/probes/nextshield"])
        self.assertIsNone(result["status"])
        self.assertEqual(result["outcome"], "LOCAL_GATEWAY_UNREACHABLE")
        self.response.read.assert_not_called()
        self.connection.close.assert_called_once()

    def test_shield_receipt_is_normalized_not_passthrough(self):
        payload={"result":"pass","source":"canonical nextshield","network":"none","hostPorts":0,
                 "testContainerRemoved":True,"fixtureRemoved":True,"revision":"a"*40,
                 "createdAt":"2026-12-16T01:47:53+00:00",
                 "health":{"exactClient":200,"noClient":"TLS rejection","wrongTrustedClient":403,
                           "untrusted":"redact-me"},
                 "mask":{"normal":"verified","strict":"verified"},
                 "restore":{"matchingReceipt":"verified","missingMask":422}}
        path=MagicMock()
        path.lstat.return_value.st_mode=stat.S_IFREG
        path.lstat.return_value.st_size=256
        path.open.return_value=io.BytesIO(json.dumps(payload).encode())
        evidence=server.load_shield_evidence(path)
        self.assertEqual(evidence["outcome"],"COMPLETED_TEST_NOT_PORTAL")
        self.assertNotIn("redact-me", json.dumps(evidence))
        self.assertEqual(server.load_shield_evidence(None)["outcome"],"NOT_ATTACHED")

    def test_static_examples_are_explicitly_unsent(self):
        for item in server.FIXTURES.values():
            self.assertFalse(item["sent"])
            self.assertIn("SYNTHETIC", item["provenance"])


if __name__ == "__main__":
    unittest.main()
