// LocalStorage + Server File Persistence for runs, history, active exam autosave, and preferences
const KEYS = {
  RUNS: "skd_cat_runs_v1",
  HISTORY: "skd_cat_history_v1",
  ACTIVE: "skd_cat_active_session_v1",
  PREFS: "skd_cat_prefs_v1",
};

const MAX_LOCAL_HISTORY = 500;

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

function reconcileRunsWithHistory(items) {
  const runs = safeRead(KEYS.RUNS, {});
  const grouped = {};
  for (const item of items) {
    if (!item || !item.packageId) continue;
    const pid = item.packageId;
    if (!grouped[pid]) {
      grouped[pid] = {
        count: 0,
        bestScore: null,
        lastPassed: null,
        lastAttemptAt: null,
        lastSeed: null,
        lastOrderSignature: null,
      };
    }
    const g = grouped[pid];
    g.count += 1;
    const tot = item.scores?.total ?? 0;
    g.bestScore = g.bestScore === null ? tot : Math.max(g.bestScore, tot);
    if (!g.lastAttemptAt || Date.parse(item.finishedAt || 0) >= Date.parse(g.lastAttemptAt)) {
      g.lastAttemptAt = item.finishedAt;
      g.lastPassed = Boolean(item.passed);
      if (item.seed) g.lastSeed = item.seed;
    }
  }

  for (const [pid, stats] of Object.entries(grouped)) {
    const prev = runs[pid] || {};
    runs[pid] = {
      ...prev,
      count: Math.max(prev.count || 0, stats.count),
      bestScore:
        prev.bestScore === null || prev.bestScore === undefined
          ? stats.bestScore
          : Math.max(prev.bestScore, stats.bestScore ?? 0),
      lastPassed: stats.lastPassed,
      lastAttemptAt: stats.lastAttemptAt || prev.lastAttemptAt || null,
      lastSeed: prev.lastSeed || stats.lastSeed || null,
    };
  }
  safeWrite(KEYS.RUNS, runs);
}

export function getPackageRunMeta(packageId) {
  const runs = safeRead(KEYS.RUNS, {});
  return (
    runs[packageId] || {
      count: 0,
      lastSeed: null,
      lastOrderSignature: null,
      bestScore: null,
      lastPassed: null,
      lastAttemptAt: null,
    }
  );
}

export function getAllRunMeta() {
  return safeRead(KEYS.RUNS, {});
}

export function recordRunStart(packageId, seed, orderSignature) {
  const runs = safeRead(KEYS.RUNS, {});
  const prev = runs[packageId] || {
    count: 0,
    lastSeed: null,
    lastOrderSignature: null,
    bestScore: null,
    lastPassed: null,
    lastAttemptAt: null,
  };
  const nextCount = prev.count + 1;
  runs[packageId] = {
    ...prev,
    count: nextCount,
    lastSeed: seed,
    lastOrderSignature: orderSignature,
    lastAttemptAt: new Date().toISOString(),
  };
  safeWrite(KEYS.RUNS, runs);
  return nextCount;
}

export function recordRunFinish(packageId, totalScore, passed) {
  const runs = safeRead(KEYS.RUNS, {});
  const prev = runs[packageId] || { count: 1 };
  const bestScore =
    prev.bestScore === null || prev.bestScore === undefined
      ? totalScore
      : Math.max(prev.bestScore, totalScore);
  runs[packageId] = {
    ...prev,
    bestScore,
    lastPassed: passed,
    lastAttemptAt: new Date().toISOString(),
  };
  safeWrite(KEYS.RUNS, runs);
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

export function getHistory() {
  return safeRead(KEYS.HISTORY, []);
}

export function setLocalHistory(items) {
  const list = Array.isArray(items) ? items.slice(0, MAX_LOCAL_HISTORY) : [];
  safeWrite(KEYS.HISTORY, list);
  reconcileRunsWithHistory(list);
  return list;
}

export function appendHistory(entry) {
  const hist = safeRead(KEYS.HISTORY, []);
  hist.unshift(entry);
  return setLocalHistory(hist);
}

export function clearHistory() {
  safeWrite(KEYS.HISTORY, []);
}

export async function syncHistoryFromServer() {
  const localItems = getHistory();
  try {
    const res = await fetch("./api/history/sync", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items: localItems }),
      cache: "no-store",
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    const syncedItems = setLocalHistory(data.items || []);
    return { synced: true, backend: data.historyBackend || "file", items: syncedItems };
  } catch {
    return { synced: false, backend: "local", items: localItems };
  }
}

export async function saveHistoryEntry(entry) {
  const localItems = appendHistory(entry);
  try {
    const res = await fetch("./api/history", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(entry),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    const backend = data.historyBackend || "file";
    if (data.item) {
      const updated = getHistory().map((it) =>
        it.id === entry.id ||
        (it.packageId === entry.packageId &&
          it.seedHex === entry.seedHex &&
          it.finishedAt === entry.finishedAt)
          ? data.item
          : it
      );
      return { savedToServer: true, backend, entry: data.item, items: setLocalHistory(updated) };
    }
    return { savedToServer: true, backend, entry, items: localItems };
  } catch {
    return { savedToServer: false, backend: "local", entry, items: localItems };
  }
}

export async function deleteHistoryEntry(id) {
  const nextLocal = getHistory().filter((it) => it.id !== id);
  setLocalHistory(nextLocal);
  try {
    const res = await fetch(`./api/history/${encodeURIComponent(id)}`, { method: "DELETE" });
    const data = await res.json().catch(() => ({}));
    return { synced: res.ok, backend: data.historyBackend || "file", items: nextLocal };
  } catch {
    return { synced: false, backend: "local", items: nextLocal };
  }
}

export async function clearAllHistory() {
  clearHistory();
  safeWrite(KEYS.RUNS, {});
  try {
    await fetch("./api/history?confirm=1", { method: "DELETE" });
    return true;
  } catch {
    return false;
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
