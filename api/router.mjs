import { handleApiOnly, sendJson } from "../lib/app_handler.mjs";

export default async function handler(req, res) {
  try {
    const rawUrl = new URL(req.url || "/", `https://${req.headers?.host || "localhost"}`);
    const rewrittenRoute = rawUrl.searchParams.get("__route");
    const prefix = (rawUrl.searchParams.get("__prefix") || "").trim();

    let pathname = rawUrl.pathname;
    if (rewrittenRoute) {
      pathname = rewrittenRoute.startsWith("/") ? rewrittenRoute : `/${rewrittenRoute}`;
    }

    const forwardParams = new URLSearchParams(rawUrl.searchParams);
    forwardParams.delete("__route");
    forwardParams.delete("__prefix");
    const qs = forwardParams.toString();

    const effectiveUrl = new URL(
      `${pathname}${qs ? `?${qs}` : ""}`,
      rawUrl.origin
    );

    const handled = await handleApiOnly(req, res, effectiveUrl, prefix);
    if (!handled && !res.headersSent) {
      sendJson(res, 404, { ok: false, error: `API route not found: ${pathname}` });
    }
  } catch (err) {
    console.error("Vercel serverless router error:", err);
    if (!res.headersSent) {
      sendJson(res, 500, { ok: false, error: err?.message || "Internal Server Error" });
    }
  }
}
