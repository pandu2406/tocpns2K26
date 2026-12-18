// LocalStorage (hanya untuk sesi aktif ujian & preferensi UI) + Server API untuk Admin History
const KEYS = {
  RUNS: "skd_cat_runs_v1",
  HISTORY: "skd_cat_history_v1",
  ACTIVE: "skd_cat_active_session_v1",
  PREFS: "skd_cat_prefs_v1",
};

function safeRead(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    if (!raw) return fallback;
    return JSON.parse(raw);
  } catch {
    return fallback;
  }
}

function safeWrite(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
}

// Hapus cache history & run metadata dari browser agar pengguna biasa tidak bisa melihat riwayat lewat localStorage
export function purgeClientHistoryCache() {
  try {
    localStorage.removeItem(KEYS.HISTORY);
    localStorage.removeItem(KEYS.RUNS);
  } catch {
    // ignore
  }
}

export function saveActiveSession(session) {
  safeWrite(KEYS.ACTIVE, session);
}

export function loadActiveSession() {
  return safeRead(KEYS.ACTIVE, null);
}

export function clearActiveSession() {
  try {
    localStorage.removeItem(KEYS.ACTIVE);
  } catch {
    // ignore
  }
}

// Write-only submit ke server setelah selesai ujian (tanpa menyimpan riwayat di localStorage)
export async function submitHistoryEntry(entry) {
  try {
    const res = await fetch("./api/history", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(entry),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    return {
      savedToServer: true,
      backend: data.historyBackend || "file",
      entry,
    };
  } catch {
    return {
      savedToServer: false,
      backend: "offline",
      entry,
    };
  }
}

// ---------------- ADMIN SESSION & HISTORY API ----------------
export async function checkAdminSession() {
  try {
    const res = await fetch("./api/admin/session", { cache: "no-store" });
    if (!res.ok) return { authenticated: false, configured: false };
    const data = await res.json();
    return {
      authenticated: Boolean(data?.authenticated),
      configured: data?.configured !== false,
    };
  } catch {
    return { authenticated: false, configured: false };
  }
}

export async function loginAdmin(password) {
  const res = await fetch("./api/admin/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ password }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    return {
      ok: false,
      error: data?.error || `Login gagal (HTTP ${res.status})`,
    };
  }
  return { ok: Boolean(data?.authenticated) };
}

export async function logoutAdmin() {
  try {
    await fetch("./api/admin/logout", { method: "POST" });
  } catch {
    // ignore
  }
  purgeClientHistoryCache();
}

export async function fetchAdminHistory() {
  try {
    const res = await fetch("./api/history", { cache: "no-store" });
    if (res.status === 401) {
      return { synced: false, unauthorized: true, backend: "protected", items: [] };
    }
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    return {
      synced: true,
      unauthorized: false,
      backend: data.historyBackend || "file",
      items: Array.isArray(data.items) ? data.items : [],
    };
  } catch {
    return { synced: false, unauthorized: false, backend: "offline", items: [] };
  }
}

export async function deleteAdminHistoryEntry(id) {
  try {
    const res = await fetch(`./api/history/${encodeURIComponent(id)}`, {
      method: "DELETE",
    });
    if (res.status === 401) {
      return { ok: false, unauthorized: true };
    }
    const data = await res.json().catch(() => ({}));
    return {
      ok: res.ok && Boolean(data?.ok),
      deleted: Boolean(data?.deleted),
      backend: data.historyBackend || "file",
    };
  } catch {
    return { ok: false, unauthorized: false };
  }
}

export async function clearAllAdminHistory() {
  try {
    const res = await fetch("./api/history?confirm=1", { method: "DELETE" });
    if (res.status === 401) {
      return { ok: false, unauthorized: true };
    }
    return { ok: res.ok, unauthorized: false };
  } catch {
    return { ok: false, unauthorized: false };
  }
}

export function getPrefs() {
  return safeRead(KEYS.PREFS, {
    theme: "light",
    fontSize: 16,
    autoAdvance: false,
    flipMode: "subtest",
    shuffleOptions: true,
    formasi: "umum",
    timerMode: "100",
    identity: {
      nama: "",
      noPeserta: "",
      instansi: "",
    },
  });
}

export function savePrefs(partial) {
  const merged = { ...getPrefs(), ...partial };
  safeWrite(KEYS.PREFS, merged);
  return merged;
}
