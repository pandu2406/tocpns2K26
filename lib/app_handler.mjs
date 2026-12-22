import os from "node:os";
import crypto from "node:crypto";
import fsSync from "node:fs";
import fs from "node:fs/promises";
import path from "node:path";
import zlib from "node:zlib";
import { fileURLToPath } from "node:url";
import { analyzeSmartQuery, scoreMasterRowSmart } from "../smart_search.mjs";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
export const ROOT_DIR = path.resolve(__dirname, "..");

function loadLocalEnvFiles() {
  for (const filename of [".env", ".env.local"]) {
    const envPath = path.join(ROOT_DIR, filename);
    if (!fsSync.existsSync(envPath)) continue;
    let raw = "";
    try {
      raw = fsSync.readFileSync(envPath, "utf-8");
    } catch {
      continue;
    }
    for (const line of raw.split(/\r?\n/)) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith("#")) continue;
      const eqIdx = trimmed.indexOf("=");
      if (eqIdx <= 0) continue;
      const key = trimmed.slice(0, eqIdx).trim();
      let val = trimmed.slice(eqIdx + 1).trim();
      if (
        (val.startsWith('"') && val.endsWith('"')) ||
        (val.startsWith("'") && val.endsWith("'"))
      ) {
        val = val.slice(1, -1);
      }
      if (key && process.env[key] === undefined) {
        process.env[key] = val;
      }
    }
  }
}

loadLocalEnvFiles();

export const PUBLIC_DIR = path.join(ROOT_DIR, "public");
export const DATA_DIR = path.join(ROOT_DIR, "data");
export const PUBLIC_DOWNLOADS_DIR = path.join(PUBLIC_DIR, "downloads");
export const HISTORY_FILE = path.join(DATA_DIR, "tryout_history.json");
export const MAPPING_OUTPUT_DIR = path.resolve(ROOT_DIR, "..", "cpns-2026-mapping", "output");

export const PORT = Number(process.env.PORT || 3080);
export const HOST = process.env.HOST || "0.0.0.0";

const SUPABASE_URL = (process.env.SUPABASE_URL || "").trim().replace(/\/+$/, "");
const SUPABASE_KEY = (
  process.env.SUPABASE_SERVICE_ROLE_KEY ||
  process.env.SUPABASE_ANON_KEY ||
  ""
).trim();
const SUPABASE_TABLE = (process.env.SUPABASE_HISTORY_TABLE || "tryout_history").trim();
const SUPABASE_HISTORY_FUNCTION = (process.env.SUPABASE_HISTORY_FUNCTION || "").trim();
const SUPABASE_APP_SECRET = (process.env.SUPABASE_APP_SECRET || "").trim();
const REDIRECT_LARGE_CSV_TO_GITHUB = process.env.REDIRECT_LARGE_CSV_TO_GITHUB === "1";
export const HAS_SUPABASE = Boolean(SUPABASE_URL && SUPABASE_KEY);

const UPSTASH_URL = (process.env.UPSTASH_REDIS_REST_URL || "").trim().replace(/\/+$/, "");
const UPSTASH_TOKEN = (process.env.UPSTASH_REDIS_REST_TOKEN || "").trim();
const UPSTASH_KEY = (process.env.UPSTASH_HISTORY_KEY || "skd_cpns_2026_history_v1").trim();
export const HAS_UPSTASH = Boolean(UPSTASH_URL && UPSTASH_TOKEN);

export function getHistoryBackendName() {
  if (HAS_SUPABASE) return "supabase";
  if (HAS_UPSTASH) return "upstash";
  return "file";
}

// ---------------- ADMIN AUTH FOR HISTORY ACCESS ----------------
const ADMIN_COOKIE_NAME = "skd_cat_admin_session";
const ADMIN_SESSION_TTL_SECONDS = 86400;

function getAdminPassword() {
  return String(process.env.HISTORY_ADMIN_PASSWORD || "").trim();
}

export function isAdminConfigured() {
  return getAdminPassword().length > 0;
}

function getAdminSigningKey() {
  const secret = (process.env.HISTORY_ADMIN_SECRET || "").trim() || getAdminPassword();
  return crypto.createHmac("sha256", secret).update("skd-cat-admin-session-v1").digest();
}

function sha256Buf(value) {
  return crypto.createHash("sha256").update(String(value ?? ""), "utf-8").digest();
}

function verifyAdminPassword(candidate) {
  const expected = getAdminPassword();
  if (!expected || typeof candidate !== "string" || !candidate) return false;
  return crypto.timingSafeEqual(sha256Buf(candidate), sha256Buf(expected));
}

function createAdminSessionToken() {
  const key = getAdminSigningKey();
  const exp = Math.floor(Date.now() / 1000) + ADMIN_SESSION_TTL_SECONDS;
  const payload = Buffer.from(JSON.stringify({ role: "admin", exp })).toString("base64url");
  const sig = crypto.createHmac("sha256", key).update(payload).digest("base64url");
  return `${payload}.${sig}`;
}

function verifyAdminSessionToken(token) {
  if (!token || !isAdminConfigured() || typeof token !== "string") return false;
  const dotIdx = token.indexOf(".");
  if (dotIdx <= 0) return false;
  const payload = token.slice(0, dotIdx);
  const sig = token.slice(dotIdx + 1);
  if (!sig) return false;
  const key = getAdminSigningKey();
  const expectedSig = crypto.createHmac("sha256", key).update(payload).digest("base64url");
  const sigBuf = Buffer.from(sig, "utf-8");
  const expBuf = Buffer.from(expectedSig, "utf-8");
  if (sigBuf.length !== expBuf.length || !crypto.timingSafeEqual(sigBuf, expBuf)) {
    return false;
  }
  try {
    const parsed = JSON.parse(Buffer.from(payload, "base64url").toString("utf-8"));
    return parsed?.role === "admin" && Number(parsed?.exp) > Math.floor(Date.now() / 1000);
  } catch {
    return false;
  }
}

function parseCookies(req) {
  const header = String(req.headers?.cookie || "");
  const cookies = {};
  for (const part of header.split(";")) {
    const eqIdx = part.indexOf("=");
    if (eqIdx <= 0) continue;
    const key = part.slice(0, eqIdx).trim();
    const rawVal = part.slice(eqIdx + 1).trim();
    if (!key) continue;
    try {
      cookies[key] = decodeURIComponent(rawVal);
    } catch {
      cookies[key] = rawVal;
    }
  }
  return cookies;
}

export function isAdminAuthenticated(req) {
  if (!isAdminConfigured()) return false;
  const headerPassword =
    typeof req.headers?.["x-admin-password"] === "string" ? req.headers["x-admin-password"] : "";
  if (headerPassword && verifyAdminPassword(headerPassword)) {
    return true;
  }
  const cookies = parseCookies(req);
  return verifyAdminSessionToken(cookies[ADMIN_COOKIE_NAME]);
}

function isHttpsRequest(req) {
  const proto = String(req.headers?.["x-forwarded-proto"] || "")
    .split(",")[0]
    .trim()
    .toLowerCase();
  return proto === "https" || Boolean(req.socket?.encrypted);
}

function buildAdminCookieHeader(value, maxAgeSeconds, req) {
  const parts = [
    `${ADMIN_COOKIE_NAME}=${encodeURIComponent(value)}`,
    "Path=/",
    "HttpOnly",
    "SameSite=Lax",
    `Max-Age=${maxAgeSeconds}`,
  ];
  if (isHttpsRequest(req)) {
    parts.push("Secure");
  }
  return parts.join("; ");
}

function normalizeBasePath(raw) {
  const trimmed = String(raw || "").trim();
  if (!trimmed || trimmed === "/") return "";
  return "/" + trimmed.replace(/^\/+|\/+$/g, "");
}

export const BASE_PATH = normalizeBasePath(
  process.env.BASE_PATH === undefined ? "/tryoutcpns2026" : process.env.BASE_PATH
);

function isVirtualInterface(name) {
  return /(vethernet|wsl|loopback|docker|vmware|virtualbox|hyper-v|vpn|tun|tap)/i.test(name);
}

export function getLanAddresses() {
  const interfaces = os.networkInterfaces();
  const results = [];
  for (const [name, entries] of Object.entries(interfaces)) {
    if (!Array.isArray(entries)) continue;
    for (const entry of entries) {
      const isIpv4 = entry.family === "IPv4" || entry.family === 4;
      if (!isIpv4 || entry.internal) continue;
      if (entry.address.startsWith("169.254.")) continue;
      results.push({
        name,
        address: entry.address,
        url: `http://${entry.address}:${PORT}`,
      });
    }
  }
  results.sort((a, b) => {
    const aVirtual = isVirtualInterface(a.name) ? 1 : 0;
    const bVirtual = isVirtualInterface(b.name) ? 1 : 0;
    if (aVirtual !== bVirtual) return aVirtual - bVirtual;
    return a.name.localeCompare(b.name);
  });
  return results;
}

export function parseRequestUrl(req) {
  const hostHeader =
    typeof req.headers?.host === "string" && req.headers.host.trim()
      ? req.headers.host.trim()
      : `localhost:${PORT}`;
  try {
    return new URL(req.url || "/", `http://${hostHeader}`);
  } catch {
    return new URL(req.url || "/", `http://localhost:${PORT}`);
  }
}

export const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".ico": "image/x-icon",
  ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  ".csv": "text/csv; charset=utf-8",
};

let formasiStore = null;
let formasiLoadPromise = null;

async function readDataJson(filename) {
  const gzPath = path.join(DATA_DIR, `${filename}.gz`);
  const plainPath = path.join(DATA_DIR, filename);
  try {
    const gzBuf = await fs.readFile(gzPath);
    return JSON.parse(zlib.gunzipSync(gzBuf).toString("utf-8"));
  } catch {
    const raw = await fs.readFile(plainPath, "utf-8");
    return JSON.parse(raw);
  }
}

export async function ensureFormasiLoaded() {
  if (formasiStore) return formasiStore;
  if (formasiLoadPromise) return formasiLoadPromise;

  formasiLoadPromise = (async () => {
    const [overview, masterList, rekapList] = await Promise.all([
      readDataJson("formasi_overview.json"),
      readDataJson("formasi_master.json"),
      readDataJson("formasi_rekap.json"),
    ]);
    const master = masterList.map((r) => ({
      ...r,
      _search: `${r.instansi} ${r.jabatan} ${r.kualifikasi} ${r.eselon1} ${r.unit} ${r.wilayah} ${r.nomorSk} ${r.catatan}`.toLowerCase(),
      _kualLower: (r.kualifikasi || "").toLowerCase(),
      _jabLower: (r.jabatan || "").toLowerCase(),
      _wilayahLower: (r.wilayah || "").toLowerCase(),
    }));
    const rekap = rekapList.map((r) => ({
      ...r,
      _search: `${r.instansi} ${r.eselon1} ${r.unit} ${r.wilayah} ${r.daftarJabatan}`.toLowerCase(),
    }));
    formasiStore = { overview, master, rekap };
    return formasiStore;
  })();

  return formasiLoadPromise;
}

export function sendJson(res, statusCode, payload, extraHeaders = {}) {
  const body = JSON.stringify(payload);
  res.writeHead(statusCode, {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store",
    "Content-Length": Buffer.byteLength(body),
    ...extraHeaders,
  });
  res.end(body);
  return true;
}

function stripPrivate(row) {
  const copy = { ...row };
  delete copy._search;
  delete copy._kualLower;
  delete copy._jabLower;
  delete copy._wilayahLower;
  return copy;
}

export async function handleFormasiApi(req, res, urlObj, basePrefix = "") {
  const pathname = urlObj.pathname;

  if (pathname === "/api/formasi/overview") {
    const store = await ensureFormasiLoaded();
    return sendJson(res, 200, store.overview);
  }

  if (pathname === "/api/formasi/search") {
    const store = await ensureFormasiLoaded();
    const q = (urlObj.searchParams.get("q") || "").trim().toLowerCase();
    const smart = urlObj.searchParams.get("smart") === "1";
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];
    const instansi = (urlObj.searchParams.get("instansi") || "").trim();
    const jenjang = (urlObj.searchParams.get("jenjang") || "").trim();
    const jalur = (urlObj.searchParams.get("jalur") || "").trim();
    const wilayah = (urlObj.searchParams.get("wilayah") || "").trim().toLowerCase();
    const sort = (urlObj.searchParams.get("sort") || (smart && q ? "relevance" : "total_desc")).trim();
    const page = Math.max(1, Number(urlObj.searchParams.get("page") || 1));
    const limit = Math.min(100, Math.max(1, Number(urlObj.searchParams.get("limit") || 50)));

    const smartPlan = smart && q ? analyzeSmartQuery(q) : null;
    const matched = [];
    let totalFormasi = 0;
    const matchCounts = { exact: 0, rumpun: 0, familiar: 0 };
    const recMap = new Map();

    for (const r of store.master) {
      if (instansi && r.instansi !== instansi) continue;
      if (jenjang && r.jenjang !== jenjang) continue;
      if (jalur) {
        const val = r[jalur] || 0;
        if (val <= 0) continue;
      }
      if (wilayah && !r._wilayahLower.includes(wilayah)) continue;

      if (smartPlan) {
        const resSmart = scoreMasterRowSmart(r, smartPlan);
        if (resSmart.score <= 0) continue;
        matchCounts[resSmart.matchType] = (matchCounts[resSmart.matchType] || 0) + 1;
        matched.push({
          ...r,
          _matchScore: resSmart.score,
          matchType: resSmart.matchType,
          matchLabel: resSmart.matchLabel,
        });

        const recKey = `${r.instansi}||${r.jabatan}`;
        const prevRec = recMap.get(recKey) || {
          instansi: r.instansi,
          jabatan: r.jabatan,
          total: 0,
          bestScore: 0,
          matchLabel: resSmart.matchLabel,
        };
        prevRec.total += r.total || 0;
        if (resSmart.score > prevRec.bestScore) {
          prevRec.bestScore = resSmart.score;
          prevRec.matchLabel = resSmart.matchLabel;
        }
        recMap.set(recKey, prevRec);
      } else {
        if (tokens.length > 0) {
          let ok = true;
          for (const t of tokens) {
            if (!r._search.includes(t)) {
              ok = false;
              break;
            }
          }
          if (!ok) continue;
        }
        matched.push(r);
      }
      totalFormasi += r.total || 0;
    }

    if (sort === "relevance" && smartPlan) {
      matched.sort((a, b) => (b._matchScore || 0) - (a._matchScore || 0) || (b.total || 0) - (a.total || 0));
    } else if (sort === "total_desc") {
      matched.sort((a, b) => (b.total || 0) - (a.total || 0));
    } else if (sort === "total_asc") {
      matched.sort((a, b) => (a.total || 0) - (b.total || 0));
    } else if (sort === "instansi_asc") {
      matched.sort((a, b) => a.instansi.localeCompare(b.instansi) || a.jabatan.localeCompare(b.jabatan));
    } else if (sort === "jabatan_asc") {
      matched.sort((a, b) => a.jabatan.localeCompare(b.jabatan) || (b.total || 0) - (a.total || 0));
    }

    const totalRows = matched.length;
    const totalPages = Math.max(1, Math.ceil(totalRows / limit));
    const safePage = Math.min(page, totalPages);
    const start = (safePage - 1) * limit;
    const rows = matched.slice(start, start + limit).map((item) => {
      const clean = stripPrivate(item);
      delete clean._matchScore;
      return clean;
    });

    let smartMeta = null;
    if (smartPlan) {
      const topRecommendations = Array.from(recMap.values())
        .sort((a, b) => b.bestScore - a.bestScore || b.total - a.total)
        .slice(0, 6);
      smartMeta = {
        detectedClusters: smartPlan.detectedClusters,
        expandedTerms: [...smartPlan.relatedMajors, ...smartPlan.familiarJabatan].slice(0, 14),
        countsByMatchType: matchCounts,
        topRecommendations,
      };
    }

    return sendJson(res, 200, {
      totalRows,
      totalFormasi,
      page: safePage,
      limit,
      totalPages,
      smartMeta,
      rows,
    });
  }

  if (pathname === "/api/formasi/rekap") {
    const store = await ensureFormasiLoaded();
    const q = (urlObj.searchParams.get("q") || "").trim().toLowerCase();
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];
    const instansi = (urlObj.searchParams.get("instansi") || "").trim();
    const page = Math.max(1, Number(urlObj.searchParams.get("page") || 1));
    const limit = Math.min(100, Math.max(1, Number(urlObj.searchParams.get("limit") || 50)));

    const matched = [];
    let totalFormasi = 0;

    for (const r of store.rekap) {
      if (instansi && r.instansi !== instansi) continue;
      if (tokens.length > 0) {
        let ok = true;
        for (const t of tokens) {
          if (!r._search.includes(t)) {
            ok = false;
            break;
          }
        }
        if (!ok) continue;
      }
      matched.push(r);
      totalFormasi += r.total || 0;
    }

    const totalRows = matched.length;
    const totalPages = Math.max(1, Math.ceil(totalRows / limit));
    const safePage = Math.min(page, totalPages);
    const start = (safePage - 1) * limit;
    const rows = matched.slice(start, start + limit).map(stripPrivate);

    return sendJson(res, 200, {
      totalRows,
      totalFormasi,
      page: safePage,
      limit,
      totalPages,
      rows,
    });
  }

  if (
    pathname === "/api/formasi/download/xlsx" ||
    pathname === "/api/formasi/download/csv" ||
    pathname === "/api/formasi/panduan"
  ) {
    const fileMap = {
      "/api/formasi/download/xlsx": {
        file: "Pemetaan_Formasi_CPNS_2026.xlsx",
        mime: MIME_TYPES[".xlsx"],
        download: true,
      },
      "/api/formasi/download/csv": {
        file: "master_formasi_cpns_2026.csv",
        mime: MIME_TYPES[".csv"],
        download: true,
      },
      "/api/formasi/panduan": {
        file: "Panduan_Acuan_CPNS_2026.html",
        mime: MIME_TYPES[".html"],
        download: false,
      },
    };
    const cfg = fileMap[pathname];
    const localTarget = path.join(PUBLIC_DOWNLOADS_DIR, cfg.file);
    const fallbackTarget = path.join(MAPPING_OUTPUT_DIR, cfg.file);

    try {
      let data;
      try {
        data = await fs.readFile(localTarget);
      } catch {
        data = await fs.readFile(fallbackTarget);
      }
      const headers = {
        "Content-Type": cfg.mime,
        "Content-Length": data.length,
        "Cache-Control": "no-store",
      };
      if (cfg.download) {
        headers["Content-Disposition"] = `attachment; filename="${cfg.file}"`;
      }
      res.writeHead(200, headers);
      return req.method === "HEAD" ? res.end() : res.end(data);
    } catch {
      // On serverless CDN platforms (e.g., Vercel), public/downloads/* is served statically via CDN
      const staticLocation =
        REDIRECT_LARGE_CSV_TO_GITHUB && cfg.file === "master_formasi_cpns_2026.csv"
          ? `https://raw.githubusercontent.com/pandu2406/tocpns2K26/main/public/downloads/${cfg.file}`
          : `${basePrefix}/downloads/${cfg.file}`;
      res.writeHead(302, { Location: staticLocation });
      return res.end();
    }
  }

  return null;
}

// ---------------- HISTORY PERSISTENCE (Supabase / Upstash / Local File) ----------------
let historyCache = null;
let historyWriteQueue = Promise.resolve();

function historyDedupeKey(entry) {
  return `${entry.packageId || ""}|${entry.seedHex || ""}|${entry.finishedAt || ""}`;
}

export function normalizeHistoryEntry(raw) {
  if (!raw || typeof raw !== "object") return null;
  const packageId = String(raw.packageId || "").trim();
  const scores = raw.scores;
  if (!packageId || !scores || typeof scores !== "object") return null;

  const finishedAt =
    raw.finishedAt && !Number.isNaN(Date.parse(raw.finishedAt))
      ? new Date(raw.finishedAt).toISOString()
      : new Date().toISOString();

  const id =
    typeof raw.id === "string" && raw.id.trim()
      ? raw.id.trim()
      : `hist-${crypto.randomUUID()}`;

  const identity =
    raw.identity && typeof raw.identity === "object"
      ? {
          nama: String(raw.identity.nama || "Peserta").slice(0, 100),
          noPeserta: String(raw.identity.noPeserta || "-").slice(0, 40),
          instansi: String(raw.identity.instansi || "Umum").slice(0, 120),
        }
      : { nama: "Peserta", noPeserta: "-", instansi: "Umum" };

  return {
    id,
    packageId,
    title: String(raw.title || packageId),
    identity,
    runNumber: Number(raw.runNumber || 1),
    seed: Number(raw.seed || 0),
    seedHex: String(raw.seedHex || "00000000"),
    sampleSeed: raw.sampleSeed ?? null,
    flipMode: raw.flipMode === "mixed" ? "mixed" : "subtest",
    shuffleOptions: raw.shuffleOptions !== false,
    formasi: String(raw.formasi || "umum"),
    timerMode: String(raw.timerMode ?? "100"),
    startedAt: raw.startedAt || finishedAt,
    finishedAt,
    durationUsedSeconds:
      raw.durationUsedSeconds === null || raw.durationUsedSeconds === undefined
        ? null
        : Math.max(0, Number(raw.durationUsedSeconds) || 0),
    answeredCount:
      raw.answeredCount === undefined
        ? Object.keys(raw.answers || {}).length
        : Math.max(0, Number(raw.answeredCount) || 0),
    emptyCount:
      raw.emptyCount === undefined
        ? Math.max(0, 110 - Object.keys(raw.answers || {}).length)
        : Math.max(0, Number(raw.emptyCount) || 0),
    answers: raw.answers && typeof raw.answers === "object" ? raw.answers : {},
    scores: {
      twk: Number(scores.twk || 0),
      tiu: Number(scores.tiu || 0),
      tkp: Number(scores.tkp || 0),
      total: Number(scores.total || 0),
      twkCorrect: Number(scores.twkCorrect || 0),
      tiuCorrect: Number(scores.tiuCorrect || 0),
      tkpFiveCount: Number(scores.tkpFiveCount || 0),
      categories: Array.isArray(scores.categories) ? scores.categories : [],
    },
    passed: Boolean(raw.passed),
  };
}

function sortHistoryNewest(items) {
  return items.sort((a, b) => Date.parse(b.finishedAt || 0) - Date.parse(a.finishedAt || 0));
}

function supabaseHeaders(extra = {}) {
  return {
    apikey: SUPABASE_KEY,
    Authorization: `Bearer ${SUPABASE_KEY}`,
    "Content-Type": "application/json",
    ...(SUPABASE_APP_SECRET ? { "x-app-secret": SUPABASE_APP_SECRET } : {}),
    ...extra,
  };
}

function entryToSupabaseRow(entry) {
  return {
    id: entry.id,
    package_id: entry.packageId,
    title: entry.title,
    peserta_nama: entry.identity?.nama || "Peserta",
    peserta_no: entry.identity?.noPeserta || "-",
    peserta_instansi: entry.identity?.instansi || "Umum",
    run_number: entry.runNumber,
    seed: entry.seed,
    seed_hex: entry.seedHex,
    sample_seed: entry.sampleSeed,
    flip_mode: entry.flipMode,
    shuffle_options: entry.shuffleOptions,
    formasi: entry.formasi,
    timer_mode: entry.timerMode,
    started_at: entry.startedAt,
    finished_at: entry.finishedAt,
    duration_used_seconds: entry.durationUsedSeconds,
    answered_count: entry.answeredCount,
    empty_count: entry.emptyCount,
    score_twk: entry.scores?.twk ?? 0,
    score_tiu: entry.scores?.tiu ?? 0,
    score_tkp: entry.scores?.tkp ?? 0,
    score_total: entry.scores?.total ?? 0,
    passed: Boolean(entry.passed),
    payload: entry,
  };
}

async function supabaseListHistory() {
  if (SUPABASE_HISTORY_FUNCTION) {
    const url = `${SUPABASE_URL}/functions/v1/${encodeURIComponent(SUPABASE_HISTORY_FUNCTION)}`;
    const resp = await fetch(url, { headers: supabaseHeaders() });
    if (!resp.ok) {
      throw new Error(`Supabase Function GET ${resp.status}: ${await resp.text()}`);
    }
    const json = await resp.json();
    const parsed = (Array.isArray(json?.items) ? json.items : [])
      .map((r) => normalizeHistoryEntry(r))
      .filter(Boolean);
    return sortHistoryNewest(parsed);
  }
  const url = `${SUPABASE_URL}/rest/v1/${encodeURIComponent(
    SUPABASE_TABLE
  )}?select=payload&order=finished_at.desc&limit=500`;
  const resp = await fetch(url, { headers: supabaseHeaders() });
  if (!resp.ok) {
    throw new Error(`Supabase GET ${resp.status}: ${await resp.text()}`);
  }
  const rows = await resp.json();
  const parsed = (Array.isArray(rows) ? rows : [])
    .map((r) => normalizeHistoryEntry(r?.payload || r))
    .filter(Boolean);
  return sortHistoryNewest(parsed);
}

async function supabaseUpsertEntries(entries, { ignoreDuplicates = false } = {}) {
  if (!entries || entries.length === 0) return;
  if (SUPABASE_HISTORY_FUNCTION) {
    const url = `${SUPABASE_URL}/functions/v1/${encodeURIComponent(SUPABASE_HISTORY_FUNCTION)}`;
    const resp = await fetch(url, {
      method: "POST",
      headers: supabaseHeaders(),
      body: JSON.stringify({ entries }),
    });
    if (!resp.ok) {
      throw new Error(`Supabase Function POST ${resp.status}: ${await resp.text()}`);
    }
    return;
  }
  const rows = entries.map(entryToSupabaseRow);
  const url = `${SUPABASE_URL}/rest/v1/${encodeURIComponent(SUPABASE_TABLE)}?on_conflict=id`;
  const resolution = ignoreDuplicates ? "ignore-duplicates" : "merge-duplicates";
  const resp = await fetch(url, {
    method: "POST",
    headers: supabaseHeaders({ Prefer: `resolution=${resolution},return=minimal` }),
    body: JSON.stringify(rows),
  });
  if (!resp.ok) {
    throw new Error(`Supabase UPSERT ${resp.status}: ${await resp.text()}`);
  }
}

async function supabaseDeleteOne(id) {
  if (SUPABASE_HISTORY_FUNCTION) {
    const url = `${SUPABASE_URL}/functions/v1/${encodeURIComponent(
      SUPABASE_HISTORY_FUNCTION
    )}?id=${encodeURIComponent(id)}`;
    const resp = await fetch(url, {
      method: "DELETE",
      headers: supabaseHeaders(),
    });
    if (!resp.ok) {
      throw new Error(`Supabase Function DELETE ${resp.status}: ${await resp.text()}`);
    }
    const json = await resp.json().catch(() => ({}));
    return Boolean(json?.deleted);
  }
  const url = `${SUPABASE_URL}/rest/v1/${encodeURIComponent(
    SUPABASE_TABLE
  )}?id=eq.${encodeURIComponent(id)}`;
  const resp = await fetch(url, {
    method: "DELETE",
    headers: supabaseHeaders({ Prefer: "return=representation" }),
  });
  if (!resp.ok) {
    throw new Error(`Supabase DELETE ${resp.status}: ${await resp.text()}`);
  }
  const deletedRows = await resp.json().catch(() => []);
  return Array.isArray(deletedRows) && deletedRows.length > 0;
}

async function supabaseClearAll() {
  if (SUPABASE_HISTORY_FUNCTION) {
    const url = `${SUPABASE_URL}/functions/v1/${encodeURIComponent(
      SUPABASE_HISTORY_FUNCTION
    )}?clear=1`;
    const resp = await fetch(url, {
      method: "DELETE",
      headers: supabaseHeaders(),
    });
    if (!resp.ok) {
      throw new Error(`Supabase Function CLEAR ${resp.status}: ${await resp.text()}`);
    }
    return;
  }
  const url = `${SUPABASE_URL}/rest/v1/${encodeURIComponent(
    SUPABASE_TABLE
  )}?id=neq.__keep_none__`;
  const resp = await fetch(url, {
    method: "DELETE",
    headers: supabaseHeaders({ Prefer: "return=minimal" }),
  });
  if (!resp.ok) {
    throw new Error(`Supabase CLEAR ${resp.status}: ${await resp.text()}`);
  }
}

export async function loadHistoryStore() {
  if (HAS_SUPABASE) {
    return await supabaseListHistory();
  }
  if (!HAS_UPSTASH && Array.isArray(historyCache)) return historyCache;

  if (HAS_UPSTASH) {
    try {
      const resp = await fetch(`${UPSTASH_URL}/get/${encodeURIComponent(UPSTASH_KEY)}`, {
        headers: { Authorization: `Bearer ${UPSTASH_TOKEN}` },
      });
      if (resp.ok) {
        const json = await resp.json();
        if (typeof json?.result === "string" && json.result.trim()) {
          const arr = JSON.parse(json.result);
          if (Array.isArray(arr)) {
            historyCache = sortHistoryNewest(arr.map(normalizeHistoryEntry).filter(Boolean));
            return historyCache;
          }
        } else if (json?.result === null) {
          historyCache = [];
          return historyCache;
        }
      }
    } catch (err) {
      console.error("Failed reading Upstash history store, falling back to local file:", err);
    }
  }

  try {
    const raw = await fs.readFile(HISTORY_FILE, "utf-8");
    const parsed = JSON.parse(raw);
    const arr = Array.isArray(parsed) ? parsed : [];
    historyCache = sortHistoryNewest(arr.map(normalizeHistoryEntry).filter(Boolean));
  } catch (err) {
    if (err && err.code === "ENOENT") {
      historyCache = [];
    } else {
      console.error("Failed reading history store:", err);
      historyCache = [];
    }
  }
  return historyCache;
}

function saveHistoryStore(items) {
  const sorted = sortHistoryNewest([...items]);
  historyCache = sorted;
  const serialized = JSON.stringify(sorted, null, 2);
  historyWriteQueue = historyWriteQueue.then(async () => {
    if (HAS_UPSTASH) {
      try {
        const resp = await fetch(`${UPSTASH_URL}/set/${encodeURIComponent(UPSTASH_KEY)}`, {
          method: "POST",
          headers: {
            Authorization: `Bearer ${UPSTASH_TOKEN}`,
            "Content-Type": "text/plain; charset=utf-8",
          },
          body: serialized,
        });
        if (!resp.ok) {
          console.error("Upstash history write failed:", resp.status);
        }
      } catch (err) {
        console.error("Upstash history write error:", err);
      }
    }
    try {
      await fs.mkdir(DATA_DIR, { recursive: true });
      const tmpFile = `${HISTORY_FILE}.tmp.${process.pid}`;
      await fs.writeFile(tmpFile, serialized, "utf-8");
      await fs.rename(tmpFile, HISTORY_FILE);
    } catch (err) {
      if (!HAS_UPSTASH) throw err;
      console.error("Local history cache write skipped:", err);
    }
  });
  return historyWriteQueue;
}

function readJsonBody(req, maxBytes = 2 * 1024 * 1024) {
  if (req.body !== undefined && req.body !== null) {
    if (typeof req.body === "string") {
      try {
        return Promise.resolve(req.body.trim() ? JSON.parse(req.body) : {});
      } catch {
        return Promise.reject(new Error("Invalid JSON body"));
      }
    }
    if (Buffer.isBuffer(req.body)) {
      try {
        const text = req.body.toString("utf-8").trim();
        return Promise.resolve(text ? JSON.parse(text) : {});
      } catch {
        return Promise.reject(new Error("Invalid JSON body"));
      }
    }
    return Promise.resolve(req.body);
  }
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size > maxBytes) {
        reject(new Error("Payload too large"));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => {
      try {
        const text = Buffer.concat(chunks).toString("utf-8").trim();
        resolve(text ? JSON.parse(text) : {});
      } catch {
        reject(new Error("Invalid JSON body"));
      }
    });
    req.on("error", reject);
  });
}

function csvCell(val) {
  const s = String(val ?? "");
  return /[",\r\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
}

export async function handleHistoryApi(req, res, urlObj) {
  const pathname = urlObj.pathname;
  const backend = getHistoryBackendName();

  // Public write-only endpoint: saves completed attempt without exposing any existing history
  if (req.method === "POST" && pathname === "/api/history") {
    let body;
    try {
      body = await readJsonBody(req);
    } catch (err) {
      return sendJson(res, 400, { ok: false, error: err.message });
    }
    const entry = normalizeHistoryEntry(body);
    if (!entry) {
      return sendJson(res, 400, { ok: false, error: "Invalid history entry" });
    }
    if (HAS_SUPABASE) {
      await supabaseUpsertEntries([entry], { ignoreDuplicates: true });
      return sendJson(res, 201, {
        ok: true,
        saved: true,
        historyBackend: backend,
        id: entry.id,
      });
    }
    const items = await loadHistoryStore();
    const key = historyDedupeKey(entry);
    const exists = items.find((it) => it.id === entry.id || historyDedupeKey(it) === key);
    if (exists) {
      return sendJson(res, 200, {
        ok: true,
        deduplicated: true,
        historyBackend: backend,
        id: exists.id,
      });
    }
    await saveHistoryStore([entry, ...items]);
    return sendJson(res, 201, {
      ok: true,
      saved: true,
      historyBackend: backend,
      id: entry.id,
    });
  }

  const isProtectedHistoryRoute =
    (req.method === "GET" && pathname === "/api/history") ||
    (req.method === "POST" && pathname === "/api/history/sync") ||
    (req.method === "DELETE" && (pathname === "/api/history" || pathname.startsWith("/api/history/"))) ||
    ((req.method === "GET" || req.method === "HEAD") &&
      (pathname === "/api/history/export/csv" || pathname === "/api/history/export/json"));

  if (!isProtectedHistoryRoute) {
    return null;
  }

  if (!isAdminAuthenticated(req)) {
    return sendJson(res, 401, {
      ok: false,
      error: "Unauthorized: Akses riwayat khusus admin.",
    });
  }

  if (req.method === "DELETE" && pathname === "/api/history") {
    if (urlObj.searchParams.get("confirm") !== "1") {
      return sendJson(res, 400, { ok: false, error: "Missing ?confirm=1" });
    }
    if (HAS_SUPABASE) {
      await supabaseClearAll();
    } else {
      await saveHistoryStore([]);
    }
    return sendJson(res, 200, { ok: true, historyBackend: backend, total: 0 });
  }

  const items = await loadHistoryStore();

  const filterList = (list) => {
    const peserta = (urlObj.searchParams.get("peserta") || "").trim().toLowerCase();
    const pkgId = (urlObj.searchParams.get("packageId") || "").trim().toLowerCase();
    return list.filter((it) => {
      if (peserta && (it.identity?.nama || "").trim().toLowerCase() !== peserta) return false;
      if (pkgId && (it.packageId || "").toLowerCase() !== pkgId) return false;
      return true;
    });
  };

  if (req.method === "GET" && pathname === "/api/history") {
    const filtered = filterList(items);
    const participants = [
      ...new Set(items.map((it) => (it.identity?.nama || "").trim()).filter(Boolean)),
    ].sort((a, b) => a.localeCompare(b, "id"));
    return sendJson(res, 200, {
      total: filtered.length,
      allTotal: items.length,
      historyBackend: backend,
      participants,
      items: filtered,
    });
  }

  if (req.method === "POST" && pathname === "/api/history/sync") {
    let body;
    try {
      body = await readJsonBody(req);
    } catch (err) {
      return sendJson(res, 400, { ok: false, error: err.message });
    }
    const incoming = Array.isArray(body?.items) ? body.items : [];
    const seenIds = new Set(items.map((it) => it.id));
    const seenKeys = new Set(items.map(historyDedupeKey));
    const newlyMerged = [];
    const next = [...items];

    for (const raw of incoming) {
      const entry = normalizeHistoryEntry(raw);
      if (!entry) continue;
      const key = historyDedupeKey(entry);
      if (seenIds.has(entry.id) || seenKeys.has(key)) continue;
      seenIds.add(entry.id);
      seenKeys.add(key);
      newlyMerged.push(entry);
      next.push(entry);
    }

    if (newlyMerged.length > 0) {
      if (HAS_SUPABASE) {
        await supabaseUpsertEntries(newlyMerged);
      } else {
        await saveHistoryStore(next);
      }
    }
    const sorted = sortHistoryNewest(next);
    return sendJson(res, 200, {
      ok: true,
      merged: newlyMerged.length,
      total: sorted.length,
      historyBackend: backend,
      items: sorted,
    });
  }

  if (req.method === "DELETE" && pathname.startsWith("/api/history/")) {
    const targetId = decodeURIComponent(pathname.slice("/api/history/".length));
    if (!targetId || targetId.includes("/")) {
      return sendJson(res, 400, { ok: false, error: "Invalid history id" });
    }
    let deleted = false;
    let total = items.length;
    if (HAS_SUPABASE) {
      deleted = await supabaseDeleteOne(targetId);
      if (deleted) total = Math.max(0, total - 1);
    } else {
      const next = items.filter((it) => it.id !== targetId);
      deleted = next.length !== items.length;
      if (deleted) await saveHistoryStore(next);
      total = next.length;
    }
    return sendJson(res, 200, { ok: true, deleted, historyBackend: backend, total });
  }

  if ((req.method === "GET" || req.method === "HEAD") && pathname === "/api/history/export/csv") {
    const filtered = filterList(items);
    const header = [
      "Tanggal",
      "Peserta",
      "No Peserta",
      "Instansi",
      "Paket ID",
      "Nama Paket",
      "Run",
      "Formasi",
      "TWK",
      "TIU",
      "TKP",
      "Total",
      "Status PG",
      "Durasi (Menit)",
      "Terjawab",
      "Seed",
    ].join(",");
    const lines = filtered.map((it) => {
      const durMin =
        it.durationUsedSeconds !== null && it.durationUsedSeconds !== undefined
          ? (it.durationUsedSeconds / 60).toFixed(1)
          : "";
      return [
        it.finishedAt,
        it.identity?.nama || "Peserta",
        it.identity?.noPeserta || "-",
        it.identity?.instansi || "Umum",
        it.packageId,
        it.title,
        it.runNumber,
        it.formasi,
        it.scores?.twk ?? 0,
        it.scores?.tiu ?? 0,
        it.scores?.tkp ?? 0,
        it.scores?.total ?? 0,
        it.passed ? "LULUS PG" : "BELUM LULUS PG",
        durMin,
        it.answeredCount ?? 0,
        it.seedHex || "",
      ]
        .map(csvCell)
        .join(",");
    });
    const csvContent = "\uFEFF" + [header, ...lines].join("\r\n");
    const buf = Buffer.from(csvContent, "utf-8");
    res.writeHead(200, {
      "Content-Type": "text/csv; charset=utf-8",
      "Content-Disposition": 'attachment; filename="riwayat_tryout_skd_2026.csv"',
      "Cache-Control": "no-store",
      "Content-Length": buf.length,
    });
    return req.method === "HEAD" ? res.end() : res.end(buf);
  }

  if ((req.method === "GET" || req.method === "HEAD") && pathname === "/api/history/export/json") {
    const filtered = filterList(items);
    const buf = Buffer.from(JSON.stringify(filtered, null, 2), "utf-8");
    res.writeHead(200, {
      "Content-Type": "application/json; charset=utf-8",
      "Content-Disposition": 'attachment; filename="riwayat_tryout_skd_2026.json"',
      "Cache-Control": "no-store",
      "Content-Length": buf.length,
    });
    return req.method === "HEAD" ? res.end() : res.end(buf);
  }

  return null;
}

export async function handleApiOnly(req, res, urlObj, basePrefix = "") {
  const urlPath = urlObj.pathname;

  if (req.method === "GET" && urlPath === "/api/admin/session") {
    return sendJson(res, 200, {
      ok: true,
      authenticated: isAdminAuthenticated(req),
      configured: isAdminConfigured(),
    });
  }

  if (req.method === "POST" && urlPath === "/api/admin/login") {
    if (!isAdminConfigured()) {
      return sendJson(res, 503, {
        ok: false,
        error: "Password admin belum dikonfigurasi di server.",
      });
    }
    let body;
    try {
      body = await readJsonBody(req, 16 * 1024);
    } catch (err) {
      return sendJson(res, 400, { ok: false, error: err.message });
    }
    const password = String(body?.password || "");
    if (!verifyAdminPassword(password)) {
      await new Promise((resolve) => setTimeout(resolve, 350));
      return sendJson(res, 401, { ok: false, error: "Password admin salah." });
    }
    const cookieHeader = buildAdminCookieHeader(
      createAdminSessionToken(),
      ADMIN_SESSION_TTL_SECONDS,
      req
    );
    return sendJson(
      res,
      200,
      { ok: true, authenticated: true },
      { "Set-Cookie": cookieHeader }
    );
  }

  if (req.method === "POST" && urlPath === "/api/admin/logout") {
    const cookieHeader = buildAdminCookieHeader("", 0, req);
    return sendJson(
      res,
      200,
      { ok: true, authenticated: false },
      { "Set-Cookie": cookieHeader }
    );
  }

  if (req.method === "GET" && urlPath === "/api/health") {
    let packagesCount = 100;
    try {
      const manifestRaw = await fs.readFile(path.join(PUBLIC_DIR, "data", "manifest.json"), "utf-8");
      const manifest = JSON.parse(manifestRaw);
      packagesCount = Array.isArray(manifest.packages) ? manifest.packages.length : 100;
    } catch {
      packagesCount = 100;
    }
    const adminAuth = isAdminAuthenticated(req);
    const payload = {
      ok: true,
      packages: packagesCount,
      historyBackend: getHistoryBackendName(),
      historyProtected: isAdminConfigured(),
      basePath: BASE_PATH || "/",
      host: HOST,
      port: PORT,
      lanUrls: getLanAddresses(),
      timestamp: new Date().toISOString(),
    };
    if (adminAuth) {
      try {
        const histItems = await loadHistoryStore();
        payload.historyCount = histItems.length;
      } catch {
        payload.historyCount = 0;
      }
    }
    return sendJson(res, 200, payload);
  }

  if (urlPath === "/api/history" || urlPath.startsWith("/api/history/")) {
    const handled = await handleHistoryApi(req, res, urlObj);
    if (handled !== null) return true;
  }

  if ((req.method === "GET" || req.method === "HEAD") && urlPath.startsWith("/api/formasi/")) {
    const handled = await handleFormasiApi(req, res, urlObj, basePrefix);
    if (handled !== null) return true;
  }

  return false;
}

export async function handleHttpRequest(req, res) {
  const urlObj = parseRequestUrl(req);
  const rawPath = urlObj.pathname;

  if (BASE_PATH && rawPath === BASE_PATH) {
    res.writeHead(302, { Location: `${BASE_PATH}/${urlObj.search}` });
    res.end();
    return;
  }

  let urlPath = rawPath;
  let effectiveUrlObj = urlObj;
  let basePrefix = "";
  if (BASE_PATH && rawPath.startsWith(`${BASE_PATH}/`)) {
    urlPath = rawPath.slice(BASE_PATH.length) || "/";
    effectiveUrlObj = new URL(`${urlPath}${urlObj.search}`, urlObj.origin);
    basePrefix = BASE_PATH;
  }

  if (urlPath === "/admin" || urlPath === "/admin/") {
    const targetPrefix = basePrefix || BASE_PATH || "";
    res.writeHead(302, { Location: `${targetPrefix}/?admin=1` });
    res.end();
    return;
  }

  if (urlPath.startsWith("/api/")) {
    const apiHandled = await handleApiOnly(req, res, effectiveUrlObj, basePrefix);
    if (apiHandled || res.headersSent) return;
  }

  if (req.method !== "GET" && req.method !== "HEAD") {
    res.writeHead(405, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Method Not Allowed");
    return;
  }

  let relPath = decodeURIComponent(urlPath);
  if (relPath === "/") {
    relPath = basePrefix ? "/tryout.html" : "/index.html";
  } else if (basePrefix && relPath === "/index.html") {
    relPath = "/tryout.html";
  }

  const safePath = path.normalize(path.join(PUBLIC_DIR, relPath));
  if (!safePath.startsWith(PUBLIC_DIR)) {
    res.writeHead(403, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Forbidden");
    return;
  }

  try {
    const stat = await fs.stat(safePath);
    const targetFile = stat.isDirectory() ? path.join(safePath, "index.html") : safePath;
    const ext = path.extname(targetFile).toLowerCase();
    const contentType = MIME_TYPES[ext] || "application/octet-stream";
    const data = await fs.readFile(targetFile);

    const cacheHeader =
      ext === ".json" || ext === ".js" || ext === ".css" || ext === ".html"
        ? "no-store"
        : "public, max-age=300";

    res.writeHead(200, {
      "Content-Type": contentType,
      "Cache-Control": cacheHeader,
      "Content-Length": data.length,
    });
    if (req.method === "HEAD") {
      res.end();
    } else {
      res.end(data);
    }
  } catch (err) {
    if (res.headersSent) return;
    if (err && (err.code === "ENOENT" || err.code === "ENOTDIR")) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("404 Not Found");
    } else {
      console.error("Server error:", err);
      res.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Internal Server Error");
    }
  }
}
