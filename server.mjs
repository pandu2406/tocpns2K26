import http from "node:http";
import {
  BASE_PATH,
  HOST,
  PORT,
  getHistoryBackendName,
  getLanAddresses,
  handleHttpRequest,
  isAdminConfigured,
} from "./lib/app_handler.mjs";

const server = http.createServer((req, res) => {
  handleHttpRequest(req, res).catch((err) => {
    console.error("Unhandled request error:", err);
    if (!res.headersSent) {
      res.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Internal Server Error");
    }
  });
});

server.listen(PORT, HOST, () => {
  console.log(`CAT SKD CPNS 2026 server running (history backend: ${getHistoryBackendName()}):`);
  console.log(`  - Local  : http://localhost:${PORT}`);
  if (BASE_PATH) {
    console.log(`  - Subpath: http://localhost:${PORT}${BASE_PATH}/`);
  }
  console.log(
    `  - Admin  : http://localhost:${PORT}${BASE_PATH}/admin (protected: ${
      isAdminConfigured() ? "yes" : "NOT CONFIGURED"
    })`
  );
  for (const item of getLanAddresses()) {
    console.log(`  - LAN (${item.name}): ${item.url}`);
  }
});
