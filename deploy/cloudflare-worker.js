// Cloudflare Worker reverse-proxy untuk rute:
//   maulanapandudinata.com/tryoutcpns2026*
//
// Ganti <USERNAME_HF> dengan username Hugging Face Anda (atau set Env Variable HF_ORIGIN di Cloudflare Worker):
const DEFAULT_HF_ORIGIN = "https://<USERNAME_HF>-tryoutcpns2026.hf.space";
const BASE_PATH = "/tryoutcpns2026";

export default {
  async fetch(request, env) {
    const hfOrigin = String((env && env.HF_ORIGIN) || DEFAULT_HF_ORIGIN).replace(/\/+$/, "");
    if (hfOrigin.includes("<USERNAME_HF>")) {
      return new Response(
        "Konfigurasi Worker belum lengkap: ganti <USERNAME_HF> di cloudflare-worker.js atau set env var HF_ORIGIN.",
        { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8" } }
      );
    }

    const reqUrl = new URL(request.url);

    // Pastikan /tryoutcpns2026 (tanpa slash akhir) di-redirect ke /tryoutcpns2026/
    if (reqUrl.pathname === BASE_PATH) {
      return Response.redirect(`${reqUrl.origin}${BASE_PATH}/${reqUrl.search}`, 302);
    }

    // Teruskan hanya request di bawah /tryoutcpns2026/
    if (!reqUrl.pathname.startsWith(`${BASE_PATH}/`)) {
      return fetch(request);
    }

    const targetUrl = `${hfOrigin}${reqUrl.pathname}${reqUrl.search}`;
    const fwdHeaders = new Headers(request.headers);
    const hfHost = new URL(hfOrigin).host;
    fwdHeaders.set("Host", hfHost);
    fwdHeaders.set("X-Forwarded-Host", reqUrl.host);
    fwdHeaders.set("X-Forwarded-Proto", "https");

    const init = {
      method: request.method,
      headers: fwdHeaders,
      redirect: "manual",
    };
    if (request.method !== "GET" && request.method !== "HEAD") {
      init.body = request.body;
    }

    const upstreamResp = await fetch(targetUrl, init);
    const respHeaders = new Headers(upstreamResp.headers);

    // Rewrite header Location jika upstream mengarahkan ke origin hf.space
    const loc = respHeaders.get("Location");
    if (loc) {
      if (loc.startsWith(hfOrigin)) {
        respHeaders.set("Location", reqUrl.origin + loc.slice(hfOrigin.length));
      } else if (loc.startsWith("/")) {
        const cleanLoc = loc.startsWith(`${BASE_PATH}/`) || loc === BASE_PATH ? loc : `${BASE_PATH}${loc}`;
        respHeaders.set("Location", `${reqUrl.origin}${cleanLoc}`);
      }
    }

    return new Response(upstreamResp.body, {
      status: upstreamResp.status,
      statusText: upstreamResp.statusText,
      headers: respHeaders,
    });
  },
};
