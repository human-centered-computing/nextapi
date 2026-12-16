const notes = {
  AUTH_REQUIRED: "Uç erişilebilir; giriş veya yetki gerekiyor. Sağlayıcı kullanılabilirliği sınanmadı.",
  UNAVAILABLE: "Yerel uç HTTP 503 döndürdü. Servisin çalıştığı doğrulanmadı.",
  REDIRECT_NOT_FOLLOWED: "Yönlendirme izlenmedi.",
  JSON_RESPONSE_OBSERVED: "JSON yanıt başlığı gözlendi. İşlev veya yetki doğrulanmadı.",
  UNEXPECTED_RESPONSE: "Beklenen API yanıtı gözlenmedi.",
  LOCAL_GATEWAY_UNREACHABLE: "Yerel ağ geçidine ulaşılamadı.",
  NOT_ATTACHED: "Bu açılışta izole Java test kaydı eklenmemiş.",
  COMPLETED_TEST_NOT_PORTAL: "İzole Java mTLS testi tamamlandı. Bu bir geçmiş test kaydıdır, portal durumu değildir."
};
for (const button of document.querySelectorAll("button[data-case]")) {
  button.addEventListener("click", async () => {
    const out = document.getElementById(button.dataset.result);
    button.disabled = true;
    out.textContent = "Kontrol ediliyor…";
    try {
      const result = await fetch(button.dataset.case,
        {cache: "no-store", credentials: "omit", redirect: "error"});
      if (!result.ok) throw new Error("HTTP " + result.status);
      const data = await result.json();
      const context = data.provenance === "ISOLATED_NEXTAI_LIVE_TEST_RECEIPT" && data.result === "12"
        ? "İzole gerçek Gemini testi: 12. Bu kayıt aktif portal rotası değildir."
        : notes[data.outcome];
      out.textContent = (context ? context + "\n\n" : "")
        + JSON.stringify(data, null, 2);
    } catch {
      out.textContent = "Yerel test aracı yanıt vermedi.";
    } finally {
      button.disabled = false;
    }
  });
}

for (const button of document.querySelectorAll("button[data-example]")) {
  const restore = async () => {
    const out = document.getElementById(button.dataset.result);
    const editor = document.getElementById(button.dataset.editor);
    button.disabled = true;
    try {
      const r = await fetch(button.dataset.example,
        {cache: "no-store", credentials: "omit", redirect: "error"});
      if (!r.ok) throw new Error("HTTP " + r.status);
      const fixture = await r.json();
      editor.value = JSON.stringify(fixture.request, null, 2);
      out.textContent = "Sentetik örnek yüklendi. Bu alan hiçbir API'ye gönderilmez.";
    } catch {
      out.textContent = "Örnek yüklenemedi.";
    } finally {
      button.disabled = false;
    }
  };
  button.addEventListener("click", restore);
  void restore();
}

const shortString = (v, max) => typeof v === "string" && v.trim().length > 0 && v.length <= max;
export function validateSample(kind, data) {
  if (data === null || typeof data !== "object" || Array.isArray(data)) return false;
  const keys = Object.keys(data).sort().join(",");
  if (kind === "ai") {
    return keys === "dataClassification,maxOutputTokens,module,purpose,text"
      && data.module === "NextAI" && data.dataClassification === "PUBLIC"
      && shortString(data.purpose, 140) && shortString(data.text, 500)
      && Number.isInteger(data.maxOutputTokens) && data.maxOutputTokens >= 1
      && data.maxOutputTokens <= 128;
  }
  return kind === "shield" && keys === "mode,text" && ["normal", "deep"].includes(data.mode)
    && shortString(data.text, 500);
}

for (const button of document.querySelectorAll("button[data-preview]")) {
  button.addEventListener("click", () => {
    const out = document.getElementById(button.dataset.result);
    const editor = document.getElementById(button.dataset.editor);
    try {
      const payload = JSON.parse(editor.value);
      if (!validateSample(button.dataset.preview, payload)) throw new Error("shape");
      const ai = button.dataset.preview === "ai";
      out.textContent = JSON.stringify({
        provenance: ai ? "SYNTHETIC_BROWSER_VALIDATION" : "SYNTHETIC_DRAFT_BROWSER_VALIDATION",
        sent: false,
        requestPreview: payload,
        illustration: ai
          ? "Örnek biçimi geçerli. Model çağrısı yapılmadı ve gerçek yanıt üretilmedi."
          : "Taslak örnek biçimi geçerli. Maskeleme yapılmadı veya koruma doğrulanmadı."
      }, null, 2);
    } catch {
      out.textContent = "Geçerli JSON, izin verilen alanlar ve 500 karakteri aşmayan sentetik metin girin. Bu örnek hiçbir yere gönderilmez.";
    }
  });
}

const moduleButton = document.getElementById("module-load");
moduleButton?.addEventListener("click", async () => {
  const status = document.getElementById("module-status");
  const wrap = document.getElementById("module-table");
  moduleButton.disabled = true;
  status.textContent = "Ön kontrol kaydı okunuyor…";
  try {
    const r = await fetch("/api/evidence/modules", {cache:"no-store",credentials:"omit",redirect:"error"});
    if (!r.ok) throw new Error("receipt unavailable");
    const data = await r.json();
    if (!Array.isArray(data.modules) || data.modules.length !== 20) {
      status.textContent = "Bu açılışta ön kontrol kaydı eklenmemiş.";
      wrap.hidden = true;
      return;
    }
    const states = {"running":"Çalışıyor","stopped":"Durmuş","not-installed":"Bu profilde kurulu değil","unknown":"Bilinmiyor"};
    const outcomes = {...notes, DOCKER_ONLY:"Yalnız Docker durumu", HTTP_JSON_RESPONSE_ONLY:"JSON yanıtı; işlev sınanmadı", NO_HTTP_RESPONSE:"Yanıt yok", OTHER_HTTP_METADATA:"Diğer HTTP yanıtı"};
    const body = wrap.querySelector("tbody");
    body.replaceChildren(...data.modules.map(m => {
      const tr = document.createElement("tr");
      const values = [m.name, states[m.dockerState], m.path ? m.method + " " + m.path + " · " + (m.status ?? "yanıt yok") : "—", outcomes[m.outcome]];
      values.forEach((value, i) => {
        const cell = document.createElement(i === 0 ? "th" : "td");
        if (i === 0) cell.scope = "row";
        cell.textContent = value ?? "Bilinmiyor";
        tr.append(cell);
      });
      return tr;
    }));
    wrap.hidden = false;
    status.textContent = "Kayıt zamanı: " + data.checkedAt + " · Docker: " + (data.dockerVerified ? "doğrulandı" : "doğrulanamadı");
  } catch {
    wrap.hidden = true;
    status.textContent = "Ön kontrol kaydı okunamadı.";
  } finally {
    moduleButton.disabled = false;
  }
});
