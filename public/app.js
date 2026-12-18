import {
  LETTERS,
  buildFlippedRun,
  generateFreshSeed,
  sampleCrossPackageQuestions,
} from "./shuffle.js";
import {
  checkAdminSession,
  clearActiveSession,
  clearAllAdminHistory,
  deleteAdminHistoryEntry,
  fetchAdminHistory,
  getPrefs,
  loadActiveSession,
  loginAdmin,
  logoutAdmin,
  purgeClientHistoryCache,
  saveActiveSession,
  savePrefs,
  submitHistoryEntry,
} from "./storage.js";
import { renderAdminLoginView, renderAnalyticsView } from "./analytics.js";
import { initFormasiView } from "./formasi.js";

const FORMASI_CONFIG = {
  umum: {
    label: "Kebutuhan Umum",
    ruleText: "TWK ≥ 65, TIU ≥ 80, dan TKP ≥ 166",
    check: (s) => s.twk >= 65 && s.tiu >= 80 && s.tkp >= 166,
    pg: { TWK: 65, TIU: 80, TKP: 166 },
  },
  cumlaude: {
    label: "Cumlaude / Diaspora",
    ruleText: "Skor Kumulatif ≥ 311 dan TIU ≥ 85",
    check: (s) => s.total >= 311 && s.tiu >= 85,
    pg: { TWK: null, TIU: 85, TKP: null, total: 311 },
  },
  khusus: {
    label: "Disabilitas / Putra-Putri Papua",
    ruleText: "Skor Kumulatif ≥ 286 dan TIU ≥ 60",
    check: (s) => s.total >= 286 && s.tiu >= 60,
    pg: { TWK: null, TIU: 60, TKP: null, total: 286 },
  },
};

const BANK_VERSION = "2026-12-10-hots-pro-v4";

const state = {
  manifest: null,
  packageCache: new Map(),
  activeTab: "dashboard",
  prestartTargetId: null, // "paket-01" .. "paket-100" or "cross"
  exam: null, // current active exam state
  timerInterval: null,
  lastResult: null,
  navFilter: "all",
  reviewFilter: "all",
  pkgSeries: "1",
  pkgSearch: "",
  pkgDifficulty: "",
  pkgStatus: "",
  serverSynced: false,
  historyBackend: "file",
  isAdmin: false,
  adminConfigured: true,
  adminHistory: [],
  adminLoginError: "",
  adminSubmitting: false,
  prefs: getPrefs(),
};

const $ = (id) => document.getElementById(id);

function applyAdminUiVisibility() {
  $("tab-btn-history")?.classList.toggle("hidden", !state.isAdmin);
  $("pkg-status-filter")?.classList.toggle("hidden", !state.isAdmin);
  if (!state.isAdmin) {
    state.pkgStatus = "";
    if ($("pkg-status-filter")) $("pkg-status-filter").value = "";
  }
}

function buildAdminRunsMeta(items) {
  const runs = {};
  for (const item of items || []) {
    const pid = item?.packageId;
    if (!pid) continue;
    if (!runs[pid]) {
      runs[pid] = {
        count: 0,
        bestScore: null,
        lastPassed: null,
        lastAttemptAt: null,
        lastSeed: null,
      };
    }
    const g = runs[pid];
    g.count += 1;
    const tot = Number(item.scores?.total || 0);
    g.bestScore = g.bestScore === null ? tot : Math.max(g.bestScore, tot);
    if (!g.lastAttemptAt || Date.parse(item.finishedAt || 0) >= Date.parse(g.lastAttemptAt)) {
      g.lastAttemptAt = item.finishedAt;
      g.lastPassed = Boolean(item.passed);
      if (item.seed) g.lastSeed = item.seed;
    }
  }
  return runs;
}

async function loadAdminHistoryFromServer() {
  const res = await fetchAdminHistory();
  if (res.unauthorized) {
    state.isAdmin = false;
    state.adminHistory = [];
    state.serverSynced = false;
    state.adminLoginError = "Sesi admin berakhir. Silakan login kembali.";
    applyAdminUiVisibility();
    return res;
  }
  state.serverSynced = Boolean(res.synced);
  if (res.backend) state.historyBackend = res.backend;
  if (res.synced) {
    state.adminHistory = res.items || [];
  }
  return res;
}

function escapeHtml(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function isSvgMarkup(str) {
  return typeof str === "string" && str.trim().startsWith("<svg");
}

function formatDuration(sec) {
  if (sec === null || sec === undefined) return "∞";
  const clamped = Math.max(0, Math.floor(sec));
  const m = Math.floor(clamped / 60);
  const s = clamped % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  const icon = theme === "dark" ? "☀️" : "🌙";
  if ($("theme-icon")) $("theme-icon").textContent = icon;
  if ($("exam-theme-toggle")) $("exam-theme-toggle").textContent = icon;
}

function applyFontSize(px) {
  const clamped = Math.max(13, Math.min(22, px));
  state.prefs = savePrefs({ fontSize: clamped });
  document.documentElement.style.setProperty("--q-font-size", `${clamped}px`);
}

function showView(viewName) {
  const isExam = viewName === "exam";
  $("main-header").classList.toggle("hidden", isExam);
  ["dashboard", "formasi", "history", "exam", "result"].forEach((name) => {
    const el = $(`view-${name}`);
    if (el) el.classList.toggle("active", name === viewName);
  });
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.nav === viewName);
  });
  window.scrollTo({ top: 0, behavior: "instant" });
}

async function fetchManifest() {
  const res = await fetch("./data/manifest.json", { cache: "no-store" });
  if (!res.ok) throw new Error(`Gagal memuat manifest.json (${res.status})`);
  state.manifest = await res.json();
  return state.manifest;
}

async function fetchPackageData(packageId) {
  if (state.packageCache.has(packageId)) {
    return state.packageCache.get(packageId);
  }
  const meta = state.manifest.packages.find((p) => p.id === packageId);
  if (!meta) throw new Error(`Paket tidak ditemukan: ${packageId}`);
  const res = await fetch(`./data/${meta.file}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`Gagal memuat ${meta.file} (${res.status})`);
  const data = await res.json();
  state.packageCache.set(packageId, data);
  return data;
}

async function fetchAllPackages() {
  const masterPkgs = state.manifest.packages.filter(
    (p) => p.tier === "master" || /^paket-(0[1-9]|10)$/.test(p.id)
  );
  const promises = masterPkgs.map((p) => fetchPackageData(p.id));
  return Promise.all(promises);
}

// ---------------- DASHBOARD ----------------
function renderDashboard() {
  if (!state.manifest) return;
  const history = state.isAdmin ? state.adminHistory : [];
  const runsMeta = state.isAdmin ? buildAdminRunsMeta(history) : {};

  if (state.isAdmin) {
    const totalRuns = history.length;
    if ($("stat-box-2-label")) $("stat-box-2-label").textContent = "Total Run Selesai";
    $("stat-total-runs").textContent = String(totalRuns);
    if ($("stat-box-2-note")) $("stat-box-2-note").textContent = "Data Server (Mode Admin)";
    if ($("stat-box-3-label")) $("stat-box-3-label").textContent = "Skor Tertinggi";

    if (history.length > 0) {
      const best = Math.max(...history.map((h) => h.scores.total));
      const passedCount = history.filter((h) => h.passed).length;
      $("stat-best-score").textContent = `${best}/550`;
      $("stat-pass-rate").textContent = `${passedCount}/${totalRuns} Lulus PG`;
    } else {
      $("stat-best-score").textContent = "—";
      $("stat-pass-rate").textContent = "Belum ada riwayat";
    }
  } else {
    if ($("stat-box-2-label")) $("stat-box-2-label").textContent = "Format CAT";
    $("stat-total-runs").textContent = "110 Soal";
    if ($("stat-box-2-note")) $("stat-box-2-note").textContent = "30 TWK • 35 TIU • 45 TKP";
    if ($("stat-box-3-label")) $("stat-box-3-label").textContent = "Passing Grade";
    $("stat-best-score").textContent = "65 / 80 / 166";
    $("stat-pass-rate").textContent = "100 Menit • Skor Maks 550";
  }

  // Resume Banner
  const active = loadActiveSession();
  const resumeBanner = $("resume-banner");
  if (active && Array.isArray(active.questions) && active.questions.length > 0) {
    const answeredCount = Object.keys(active.answers || {}).length;
    const who = active.identity?.nama ? `${active.identity.nama} • ` : "";
    $("resume-title").textContent = active.title;
    $("resume-meta").textContent = `${who}Run #${active.runNumber} • Seed #${active.seedHex} • Terjawab ${answeredCount}/${active.questions.length} soal`;
    resumeBanner.classList.remove("hidden");
  } else {
    resumeBanner.classList.add("hidden");
  }

  // Package progress strip & filters for 100 packages
  const allPackages = state.manifest.packages || [];
  const triedPkgCount = allPackages.filter((p) => (runsMeta[p.id]?.count || 0) > 0).length;
  const passedPkgCount = allPackages.filter((p) => Boolean(runsMeta[p.id]?.lastPassed)).length;
  const progressStrip = $("pkg-progress-summary");
  if (progressStrip) {
    progressStrip.innerHTML = state.isAdmin
      ? `
      <span>Progres 100 Paket (Admin): <strong>${triedPkgCount}/${allPackages.length}</strong> paket pernah dicoba • <strong>${passedPkgCount}</strong> paket lulus PG terakhir</span>
      <span class="muted small">Menampilkan seri/filter aktif</span>
    `
      : `
      <span>Tersedia <strong>${allPackages.length} Paket</strong> lengkap CAT SKD HOTS Pro v4 (30 TWK • 35 TIU • 45 TKP)</span>
      <span class="muted small">Pilih seri atau level soal di bawah</span>
    `;
  }

  $("pkg-series-tabs")
    ?.querySelectorAll("[data-series]")
    .forEach((btn) => btn.classList.toggle("active", btn.dataset.series === state.pkgSeries));

  const qSearch = state.pkgSearch.trim().toLowerCase();
  const filteredPkgs = allPackages.filter((pkg) => {
    if (!qSearch && state.pkgSeries !== "all" && String(pkg.series || 1) !== state.pkgSeries) {
      return false;
    }
    if (qSearch) {
      const hay = `${pkg.code} ${pkg.title} ${pkg.description} ${pkg.difficulty}`.toLowerCase();
      if (!hay.includes(qSearch)) return false;
    }
    if (state.pkgDifficulty && pkg.difficulty !== state.pkgDifficulty) return false;
    if (state.isAdmin) {
      const rm = runsMeta[pkg.id] || { count: 0, lastPassed: null };
      if (state.pkgStatus === "untried" && rm.count > 0) return false;
      if (state.pkgStatus === "tried" && rm.count === 0) return false;
      if (state.pkgStatus === "passed" && !rm.lastPassed) return false;
    }
    return true;
  });

  // Filtered Package Cards
  const grid = $("packages-grid");
  grid.innerHTML = "";
  if (filteredPkgs.length === 0) {
    grid.innerHTML = `<div class="card" style="grid-column:1/-1;"><p class="muted" style="margin:0;">Tidak ada paket yang cocok dengan filter/pencarian saat ini.</p></div>`;
  }
  for (const pkg of filteredPkgs) {
    const rm = runsMeta[pkg.id] || { count: 0, bestScore: null, lastPassed: null };
    const diffClass =
      pkg.difficulty === "Dasar"
        ? "pill-info"
        : pkg.difficulty === "Menengah"
        ? "pill-accent"
        : pkg.difficulty === "HOTS"
        ? "pill-warn"
        : "pill-danger";

    const tierLabel = pkg.tier === "master" ? `<span class="spec-chip">Master Inti</span>` : `<span class="spec-chip">Seri ${pkg.series || 2}</span>`;

    const runLine = !state.isAdmin
      ? "110 Soal • Auto-Flip ⇄"
      : rm.count > 0
      ? `Dijalankan <strong>${rm.count}×</strong> • Terbaik: <strong>${rm.bestScore ?? "—"}/550</strong>`
      : "Belum pernah dicoba";

    const card = document.createElement("article");
    card.className = "pkg-card";
    card.innerHTML = `
      <div>
        <div class="pkg-card-top">
          <span class="pkg-code">${escapeHtml(pkg.code)}</span>
          <span class="pill ${diffClass}">${escapeHtml(pkg.difficulty)}</span>
        </div>
        <h4 class="pkg-title">${escapeHtml(pkg.title)}</h4>
        <p class="pkg-desc">${escapeHtml(pkg.description)}</p>
      </div>
      <div>
        <div class="pkg-specs">
          ${tierLabel}
          <span class="spec-chip">TWK 30</span>
          <span class="spec-chip">TIU 35 (5 Figural)</span>
          <span class="spec-chip">TKP 45</span>
        </div>
      </div>
      <div class="pkg-meta-footer">
        <div class="pkg-run-status">${runLine}</div>
        <button type="button" class="btn btn-primary btn-sm" data-start-pkg="${escapeHtml(pkg.id)}">
          ${state.isAdmin && rm.count > 0 ? "Mulai Run Baru ⇄" : "Mulai Tryout →"}
        </button>
      </div>
    `;
    grid.appendChild(card);
  }

  grid.querySelectorAll("[data-start-pkg]").forEach((btn) => {
    btn.addEventListener("click", () => openPrestartModal(btn.dataset.startPkg));
  });

  // Render Sumber & Referensi Bank Soal
  const sourcesEl = $("sources-list");
  if (sourcesEl && Array.isArray(state.manifest.sources)) {
    sourcesEl.innerHTML = state.manifest.sources
      .map((grp) => {
        const linksHtml =
          Array.isArray(grp.links) && grp.links.length > 0
            ? `<div class="source-links-row">${grp.links
                .map(
                  (lk) =>
                    `<a class="source-link-chip" href="${escapeHtml(lk.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(
                      lk.label
                    )} ↗</a>`
                )
                .join("")}</div>`
            : "";
        return `
          <div class="source-box">
            <h4>${escapeHtml(grp.group)}</h4>
            <ul>
              ${grp.items.map((it) => `<li>${escapeHtml(it)}</li>`).join("")}
            </ul>
            ${linksHtml}
          </div>
        `;
      })
      .join("");
  }
}

// ---------------- HISTORY & ANALYTICS (ADMIN ONLY) ----------------
function renderHistory() {
  if (!state.isAdmin) {
    renderAdminLoginView({
      configured: state.adminConfigured,
      errorMessage: state.adminLoginError,
      isSubmitting: state.adminSubmitting,
      onLogin: async (password) => {
        state.adminSubmitting = true;
        state.adminLoginError = "";
        renderHistory();
        try {
          const loginRes = await loginAdmin(password);
          if (!loginRes.ok) {
            state.adminLoginError = loginRes.error || "Password admin salah.";
            return;
          }
          state.isAdmin = true;
          state.adminLoginError = "";
          applyAdminUiVisibility();
          await loadAdminHistoryFromServer();
          renderDashboard();
        } finally {
          state.adminSubmitting = false;
          renderHistory();
        }
      },
      onBackToDashboard: () => {
        renderDashboard();
        showView("dashboard");
      },
    });
    return;
  }

  renderAnalyticsView({
    manifest: state.manifest,
    history: state.adminHistory,
    serverSynced: state.serverSynced,
    historyBackend: state.historyBackend,
    onOpenReview: (idOrIdx) => reopenHistoryResult(idOrIdx),
    onDeleteEntry: async (id) => {
      const res = await deleteAdminHistoryEntry(id);
      if (res.unauthorized) {
        state.isAdmin = false;
        state.adminHistory = [];
        state.adminLoginError = "Sesi admin berakhir. Silakan login kembali.";
        applyAdminUiVisibility();
        renderHistory();
        renderDashboard();
        return;
      }
      if (res.ok) {
        state.adminHistory = state.adminHistory.filter((it) => it.id !== id);
        if (res.backend) state.historyBackend = res.backend;
      }
      renderHistory();
      renderDashboard();
    },
    onClearAll: async () => {
      const res = await clearAllAdminHistory();
      if (res.unauthorized) {
        state.isAdmin = false;
        state.adminHistory = [];
        state.adminLoginError = "Sesi admin berakhir. Silakan login kembali.";
        applyAdminUiVisibility();
      } else if (res.ok) {
        state.adminHistory = [];
      }
      renderHistory();
      renderDashboard();
    },
    onRefresh: async () => {
      await loadAdminHistoryFromServer();
      renderHistory();
      renderDashboard();
    },
    onLogout: async () => {
      await logoutAdmin();
      state.isAdmin = false;
      state.adminHistory = [];
      state.serverSynced = false;
      state.adminLoginError = "";
      applyAdminUiVisibility();
      if (window.location.search.includes("admin=")) {
        window.history.replaceState({}, "", window.location.pathname);
      }
      renderDashboard();
      showView("dashboard");
    },
    onStartPackage: (pkgId) => openPrestartModal(pkgId),
    onRerender: () => renderHistory(),
  });
}

async function reopenHistoryResult(idOrIdx) {
  if (!state.isAdmin) return;
  const hist = state.adminHistory;
  const entry =
    typeof idOrIdx === "number"
      ? hist[idOrIdx]
      : hist.find((it) => it.id === idOrIdx) || hist[Number(idOrIdx)];
  if (!entry) return;
  let rawQuestions;
  if (entry.packageId === "cross") {
    const allPkgs = await fetchAllPackages();
    rawQuestions = sampleCrossPackageQuestions(allPkgs, entry.sampleSeed || entry.seed);
  } else {
    const pkg = await fetchPackageData(entry.packageId);
    rawQuestions = pkg.questions;
  }

  const flipped = buildFlippedRun(rawQuestions, {
    mode: entry.flipMode,
    shuffleOptions: entry.shuffleOptions,
    fixedSeed: entry.seed,
  });

  state.lastResult = {
    ...entry,
    questions: flipped.questions,
  };
  state.reviewFilter = "all";
  renderResultView();
  showView("result");
}

// ---------------- PRE-START MODAL ----------------
function openPrestartModal(targetId) {
  state.prestartTargetId = targetId;
  const prefs = state.prefs;
  const idPrefs = prefs.identity || {};

  $("cfg-nama").value = idPrefs.nama || "";
  $("cfg-no-peserta").value = idPrefs.noPeserta || "";
  $("cfg-instansi").value = idPrefs.instansi || "";
  $("cfg-formasi").value = prefs.formasi || "umum";
  $("cfg-flip-mode").value = prefs.flipMode || "subtest";
  $("cfg-timer").value = String(prefs.timerMode ?? "100");
  $("cfg-shuffle-options").checked = prefs.shuffleOptions !== false;
  $("cfg-auto-advance").checked = Boolean(prefs.autoAdvance);

  const runMeta = state.isAdmin
    ? buildAdminRunsMeta(state.adminHistory)[targetId] || { count: 0, lastSeed: null }
    : { count: 0, lastSeed: null };

  if (targetId === "cross") {
    $("prestart-badge").textContent = "Mode Ekstra • 110 Soal";
    $("prestart-title").textContent = "Tryout Campuran Lintas 10 Paket";
    $("prestart-desc").textContent =
      "Mengambil 30 TWK, 35 TIU (Verbal, Numerik, Figural), dan 45 TKP secara acak dari total 1.100 soal lintas Paket 01–10.";
  } else {
    const pkgMeta = state.manifest.packages.find((p) => p.id === targetId);
    $("prestart-badge").textContent = pkgMeta.code;
    $("prestart-title").textContent = pkgMeta.title;
    $("prestart-desc").textContent = pkgMeta.description;
  }

  $("prestart-run-info").innerHTML =
    state.isAdmin && runMeta.count > 0
      ? `Anda sudah menjalankan paket ini <strong>${runMeta.count}×</strong> (Seed terakhir: <code>#${(
          runMeta.lastSeed >>> 0
        )
          .toString(16)
          .toUpperCase()
          .padStart(8, "0")}</code>). Run berikutnya (<strong>Run #${
          runMeta.count + 1
        }</strong>) otomatis mengacak ulang urutan soal dan opsi jawaban.`
      : `Urutan soal dan opsi jawaban A–E otomatis di-flip dengan seed kriptografis baru pada setiap percobaan.`;

  $("modal-prestart").classList.remove("hidden");
}

function closePrestartModal() {
  $("modal-prestart").classList.add("hidden");
}

async function startNewExamFromConfig(e) {
  e.preventDefault();
  const targetId = state.prestartTargetId;
  if (!targetId) return;

  const nama = $("cfg-nama").value.trim();
  if (!nama) {
    $("cfg-nama").focus();
    return;
  }
  const rawNo = $("cfg-no-peserta").value.trim();
  const instansi = $("cfg-instansi").value.trim();
  const formasi = $("cfg-formasi").value;
  const flipMode = $("cfg-flip-mode").value;
  const timerMode = $("cfg-timer").value;
  const shuffleOptions = $("cfg-shuffle-options").checked;
  const autoAdvance = $("cfg-auto-advance").checked;

  state.prefs = savePrefs({
    formasi,
    flipMode,
    timerMode,
    shuffleOptions,
    autoAdvance,
    identity: {
      nama,
      noPeserta: rawNo,
      instansi,
    },
  });

  closePrestartModal();

  const prevMeta = state.isAdmin
    ? buildAdminRunsMeta(state.adminHistory)[targetId] || { count: 0, lastSeed: null }
    : { count: 0, lastSeed: null };
  let title = "";
  let rawQuestions = [];
  let sampleSeed = null;

  if (targetId === "cross") {
    title = "Campuran Lintas 10 Paket";
    const allPkgs = await fetchAllPackages();
    sampleSeed = generateFreshSeed(prevMeta.lastSeed);
    rawQuestions = sampleCrossPackageQuestions(allPkgs, sampleSeed);
  } else {
    const pkg = await fetchPackageData(targetId);
    title = `${pkg.code}: ${pkg.title}`;
    rawQuestions = pkg.questions;
  }

  const flipped = buildFlippedRun(rawQuestions, {
    mode: flipMode,
    shuffleOptions,
    previousSeed: prevMeta.lastSeed,
    previousOrderSignature: null,
  });

  const runNumber = (prevMeta.count || 0) + 1;
  const minutes = Number(timerMode);
  const remainingSeconds = minutes > 0 ? minutes * 60 : null;
  const noPeserta = rawNo || `CAT-2026-${flipped.seedHex.slice(0, 4)}`;

  state.exam = {
    bankVersion: BANK_VERSION,
    packageId: targetId,
    title,
    identity: {
      nama,
      noPeserta,
      instansi: instansi || "Umum",
    },
    runNumber,
    seed: flipped.seed,
    seedHex: flipped.seedHex,
    sampleSeed,
    flipMode,
    shuffleOptions,
    formasi,
    timerMode,
    totalSeconds: remainingSeconds,
    remainingSeconds,
    startedAt: new Date().toISOString(),
    currentIndex: 0,
    answers: {}, // { [index]: "A".."E" }
    flags: {}, // { [index]: true }
    questions: flipped.questions,
  };

  state.navFilter = "all";
  saveActiveSession(state.exam);
  enterExamRoom();
}

// ---------------- EXAM ROOM ----------------
function enterExamRoom() {
  const ex = state.exam;
  if (!ex) return;

  $("exam-pkg-title").textContent = ex.title;
  $("exam-run-badge").textContent = `Run #${ex.runNumber} • Seed #${ex.seedHex}`;
  const modeTxt = ex.flipMode === "mixed" ? "Auto-Flip Campur Total" : "Auto-Flip per Subtes";
  const pgTxt = FORMASI_CONFIG[ex.formasi]?.label || ex.formasi;
  const whoTxt = ex.identity?.nama ? `Peserta: ${ex.identity.nama} (${ex.identity.noPeserta}) • ` : "";
  $("exam-mode-label").textContent = `${whoTxt}${modeTxt} • ${pgTxt}`;
  $("chk-auto-advance").checked = Boolean(state.prefs.autoAdvance);

  $("nav-filter-tabs")
    .querySelectorAll(".filter-chip")
    .forEach((c) => c.classList.toggle("active", c.dataset.filter === state.navFilter));

  showView("exam");
  renderQuestion();
  renderNavGrid();
  startExamTimer();
}

function startExamTimer() {
  stopExamTimer();
  updateTimerUI();
  if (state.exam.remainingSeconds === null) return;

  let ticks = 0;
  state.timerInterval = setInterval(() => {
    if (!state.exam) return;
    state.exam.remainingSeconds = Math.max(0, state.exam.remainingSeconds - 1);
    updateTimerUI();
    ticks++;
    if (ticks % 5 === 0) {
      saveActiveSession(state.exam);
    }
    if (state.exam.remainingSeconds <= 0) {
      stopExamTimer();
      finalizeExam();
    }
  }, 1000);
}

function stopExamTimer() {
  if (state.timerInterval) {
    clearInterval(state.timerInterval);
    state.timerInterval = null;
  }
}

function updateTimerUI() {
  const box = $("exam-timer-box");
  const label = $("exam-timer");
  const sec = state.exam?.remainingSeconds;
  label.textContent = formatDuration(sec);
  box.classList.remove("warning", "critical");
  if (sec !== null && sec !== undefined) {
    if (sec <= 180) box.classList.add("critical");
    else if (sec <= 600) box.classList.add("warning");
  }
}

function renderQuestion() {
  const ex = state.exam;
  if (!ex) return;
  const idx = ex.currentIndex;
  const q = ex.questions[idx];
  const total = ex.questions.length;

  $("q-number-label").textContent = `Soal ${idx + 1} / ${total}`;
  const subBadge = $("q-subtest-badge");
  subBadge.textContent = q.subtest;
  subBadge.className = `subtest-badge subtest-${q.subtest}`;

  $("q-kategori-label").textContent = q.kategori;
  $("q-orig-id").textContent = `ID Asli: ${q.origId || q.id}`;
  $("q-answered-summary").textContent = `Terjawab: ${Object.keys(ex.answers).length} / ${total}`;

  $("q-stem").textContent = q.soal;

  const figStage = $("q-figural-stage");
  if (q.svg) {
    figStage.innerHTML = q.svg;
    figStage.classList.remove("hidden");
  } else {
    figStage.innerHTML = "";
    figStage.classList.add("hidden");
  }

  const optsContainer = $("q-options");
  const hasSvgOpts = LETTERS.some((l) => isSvgMarkup(q.opsi[l]));
  optsContainer.className = hasSvgOpts ? "q-options figural-grid" : "q-options";
  optsContainer.innerHTML = "";

  const chosen = ex.answers[idx];
  LETTERS.forEach((letter) => {
    const val = q.opsi[letter];
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "opt-btn" + (hasSvgOpts ? " fig-opt-card" : "") + (chosen === letter ? " selected" : "");
    btn.dataset.letter = letter;

    if (isSvgMarkup(val)) {
      btn.innerHTML = `<span class="opt-letter">${letter}</span><div>${val}</div>`;
    } else {
      btn.innerHTML = `<span class="opt-letter">${letter}</span><span>${escapeHtml(val)}</span>`;
    }

    btn.addEventListener("click", () => selectOption(letter));
    optsContainer.appendChild(btn);
  });

  const flagBtn = $("btn-flag-q");
  const isFlagged = Boolean(ex.flags[idx]);
  flagBtn.classList.toggle("active", isFlagged);
  flagBtn.textContent = isFlagged ? "Ditandai Ragu ✓" : "Ragu-ragu (R)";

  $("btn-prev-q").disabled = idx === 0;
  $("btn-save-next").textContent = idx === total - 1 ? "Simpan (Soal Terakhir)" : "Simpan & Lanjutkan →";
}

function selectOption(letter) {
  const ex = state.exam;
  if (!ex) return;
  ex.answers[ex.currentIndex] = letter;
  saveActiveSession(ex);
  renderQuestion();
  renderNavGrid();

  if (state.prefs.autoAdvance && ex.currentIndex < ex.questions.length - 1) {
    setTimeout(() => {
      if (state.exam && state.exam.currentIndex < state.exam.questions.length - 1) {
        goToQuestion(state.exam.currentIndex + 1);
      }
    }, 160);
  }
}

function clearCurrentAnswer() {
  const ex = state.exam;
  if (!ex) return;
  delete ex.answers[ex.currentIndex];
  saveActiveSession(ex);
  renderQuestion();
  renderNavGrid();
}

function toggleFlagCurrent() {
  const ex = state.exam;
  if (!ex) return;
  if (ex.flags[ex.currentIndex]) {
    delete ex.flags[ex.currentIndex];
  } else {
    ex.flags[ex.currentIndex] = true;
  }
  saveActiveSession(ex);
  renderQuestion();
  renderNavGrid();
}

function goToQuestion(idx) {
  const ex = state.exam;
  if (!ex) return;
  if (idx < 0 || idx >= ex.questions.length) return;
  ex.currentIndex = idx;
  saveActiveSession(ex);
  renderQuestion();
  renderNavGrid();
  $("nav-pane").classList.remove("open");
}

function renderNavGrid() {
  const ex = state.exam;
  if (!ex) return;
  const grid = $("nav-grid");
  grid.innerHTML = "";

  ex.questions.forEach((q, idx) => {
    const answered = Boolean(ex.answers[idx]);
    const flagged = Boolean(ex.flags[idx]);
    const f = state.navFilter;

    let visible = true;
    if (f === "TWK" || f === "TIU" || f === "TKP") visible = q.subtest === f;
    else if (f === "flagged") visible = flagged;
    else if (f === "empty") visible = !answered;
    if (!visible) return;

    const btn = document.createElement("button");
    btn.type = "button";
    let cls = "nav-num-btn";
    if (flagged) cls += " flagged";
    else if (answered) cls += " answered";
    if (idx === ex.currentIndex) cls += " current";
    btn.className = cls;
    btn.textContent = String(idx + 1);
    btn.title = `Soal ${idx + 1} (${q.subtest})`;
    btn.addEventListener("click", () => goToQuestion(idx));
    grid.appendChild(btn);
  });
}

function openFinishModal() {
  const ex = state.exam;
  if (!ex) return;
  const total = ex.questions.length;
  const answered = Object.keys(ex.answers).length;
  const flagged = Object.keys(ex.flags).length;
  const empty = total - answered;
  $("finish-summary").innerHTML =
    `Anda telah menjawab <strong>${answered}</strong> dari <strong>${total}</strong> soal` +
    (empty > 0 ? ` (masih ada <strong>${empty}</strong> soal kosong` : " (seluruh soal terjawab") +
    (flagged > 0 ? `, <strong>${flagged}</strong> ditandai ragu-ragu` : "") +
    `${empty > 0 ? ")" : ")"}. Yakin ingin mengumpulkan sekarang?`;
  $("modal-finish").classList.remove("hidden");
}

function closeFinishModal() {
  $("modal-finish").classList.add("hidden");
}

function computeScores(questions, answers) {
  let twk = 0;
  let tiu = 0;
  let tkp = 0;
  let twkCorrect = 0;
  let tiuCorrect = 0;
  let tkpFiveCount = 0;

  const catMap = {};

  questions.forEach((q, idx) => {
    const ans = answers[idx];
    if (!catMap[q.kategori]) {
      catMap[q.kategori] = {
        subtest: q.subtest,
        kategori: q.kategori,
        count: 0,
        score: 0,
        maxScore: 0,
      };
    }
    const cm = catMap[q.kategori];
    cm.count += 1;
    cm.maxScore += 5;

    if (!ans) return;

    if (q.subtest === "TWK") {
      if (ans === q.kunci) {
        twk += 5;
        twkCorrect += 1;
        cm.score += 5;
      }
    } else if (q.subtest === "TIU") {
      if (ans === q.kunci) {
        tiu += 5;
        tiuCorrect += 1;
        cm.score += 5;
      }
    } else if (q.subtest === "TKP") {
      const pts = Number(q.skor?.[ans] || 0);
      tkp += pts;
      cm.score += pts;
      if (pts === 5) tkpFiveCount += 1;
    }
  });

  return {
    twk,
    tiu,
    tkp,
    total: twk + tiu + tkp,
    twkCorrect,
    tiuCorrect,
    tkpFiveCount,
    categories: Object.values(catMap),
  };
}

async function finalizeExam() {
  closeFinishModal();
  stopExamTimer();
  const ex = state.exam;
  if (!ex) return;

  const scores = computeScores(ex.questions, ex.answers);
  const fCfg = FORMASI_CONFIG[ex.formasi] || FORMASI_CONFIG.umum;
  const passed = fCfg.check(scores);
  const finishedIso = new Date().toISOString();
  const answeredCount = Object.keys(ex.answers || {}).length;
  const emptyCount = Math.max(0, ex.questions.length - answeredCount);

  let durationUsedSeconds = null;
  if (ex.totalSeconds !== null && ex.remainingSeconds !== null) {
    durationUsedSeconds = Math.max(0, ex.totalSeconds - ex.remainingSeconds);
  } else if (ex.startedAt) {
    durationUsedSeconds = Math.max(0, Math.round((Date.now() - Date.parse(ex.startedAt)) / 1000));
  }

  const entryId =
    typeof crypto !== "undefined" && crypto.randomUUID
      ? `hist-${crypto.randomUUID()}`
      : `hist-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;

  const resultRecord = {
    id: entryId,
    packageId: ex.packageId,
    title: ex.title,
    identity: ex.identity || { nama: "Peserta", noPeserta: "-", instansi: "Umum" },
    runNumber: ex.runNumber,
    seed: ex.seed,
    seedHex: ex.seedHex,
    sampleSeed: ex.sampleSeed || null,
    flipMode: ex.flipMode,
    shuffleOptions: ex.shuffleOptions,
    formasi: ex.formasi,
    timerMode: ex.timerMode,
    startedAt: ex.startedAt,
    finishedAt: finishedIso,
    durationUsedSeconds,
    answeredCount,
    emptyCount,
    answers: ex.answers,
    scores,
    passed,
  };

  const saveRes = await submitHistoryEntry(resultRecord);
  state.serverSynced = saveRes.savedToServer;
  if (saveRes.backend) state.historyBackend = saveRes.backend;
  if (state.isAdmin && saveRes.savedToServer) {
    state.adminHistory = [resultRecord, ...state.adminHistory];
  }
  clearActiveSession();

  state.lastResult = {
    ...saveRes.entry,
    questions: ex.questions,
  };
  state.exam = null;
  state.reviewFilter = "all";

  renderResultView();
  showView("result");
}

// ---------------- RESULT & PEMBAHASAN ----------------
function renderResultView() {
  const res = state.lastResult;
  if (!res) return;
  const fCfg = FORMASI_CONFIG[res.formasi] || FORMASI_CONFIG.umum;
  const { scores, passed } = res;

  const idInfo = res.identity?.nama
    ? `<div style="margin-top:6px;font-size:0.92rem;">Peserta: <strong>${escapeHtml(res.identity.nama)}</strong> • No. <code>${escapeHtml(
        res.identity.noPeserta || "-"
      )}</code> • Tujuan: <strong>${escapeHtml(res.identity.instansi || "Umum")}</strong></div>`
    : "";

  const banner = $("result-status-banner");
  banner.className = `result-banner ${passed ? "passed" : "failed"}`;
  banner.innerHTML = `
    <div>
      <span class="pill ${passed ? "pill-success" : "pill-danger"}">
        ${passed ? "LULUS AMBANG BATAS (PASSING GRADE)" : "BELUM LULUS AMBANG BATAS"}
      </span>
      <h2 style="margin:8px 0 4px;">${escapeHtml(res.title)}</h2>
      <p style="margin:0;" class="muted">
        Formasi <strong>${escapeHtml(fCfg.label)}</strong> (${escapeHtml(fCfg.ruleText)})
      </p>
      ${idInfo}
    </div>
    <div style="text-align:right;">
      <div class="muted small">Skor Total SKD</div>
      <div class="result-total-score">${scores.total} <span style="font-size:1rem;font-weight:600;color:var(--muted);">/ 550</span></div>
    </div>
  `;

  const subCards = $("result-subtest-cards");
  const subDefs = [
    {
      key: "TWK",
      score: scores.twk,
      max: 150,
      pg: fCfg.pg.TWK,
      detail: `${scores.twkCorrect} / 30 benar`,
    },
    {
      key: "TIU",
      score: scores.tiu,
      max: 175,
      pg: fCfg.pg.TIU,
      detail: `${scores.tiuCorrect} / 35 benar`,
    },
    {
      key: "TKP",
      score: scores.tkp,
      max: 225,
      pg: fCfg.pg.TKP,
      detail: `${scores.tkpFiveCount} / 45 skor maksimal (5)`,
    },
  ];

  subCards.innerHTML = subDefs
    .map((sd) => {
      const pct = Math.min(100, Math.round((sd.score / sd.max) * 100));
      const subPass = sd.pg === null ? true : sd.score >= sd.pg;
      const pgLabel = sd.pg === null ? "Mengikuti Kumulatif" : `Ambang Batas: ${sd.pg}`;
      return `
        <div class="score-card">
          <div class="score-card-top">
            <span class="subtest-badge subtest-${sd.key}">${sd.key}</span>
            <span class="pill ${subPass ? "pill-success" : "pill-danger"}">${
              sd.pg === null ? "Subtes" : subPass ? "Memenuhi PG" : "Di Bawah PG"
            }</span>
          </div>
          <div class="score-big">${sd.score} <span class="muted small">/ ${sd.max}</span></div>
          <div class="progress-track">
            <div class="progress-fill ${subPass ? "pass" : "fail"}" style="width:${pct}%"></div>
          </div>
          <div style="display:flex;justify-content:space-between;" class="muted small">
            <span>${sd.detail}</span>
            <span>${pgLabel}</span>
          </div>
        </div>
      `;
    })
    .join("");

  $("result-run-meta").textContent = `Run #${res.runNumber} • Seed #${res.seedHex}`;

  $("review-filter-tabs")
    .querySelectorAll(".filter-chip")
    .forEach((c) => c.classList.toggle("active", c.dataset.rfilter === state.reviewFilter));

  const catGrid = $("result-category-breakdown");
  catGrid.innerHTML = scores.categories
    .map((c) => {
      const pct = c.maxScore > 0 ? Math.round((c.score / c.maxScore) * 100) : 0;
      return `
        <div class="cat-item">
          <div class="cat-item-top">
            <span>${escapeHtml(c.kategori)}</span>
            <span>${c.score}/${c.maxScore} (${pct}%)</span>
          </div>
          <div class="muted small">${c.subtest} • ${c.count} soal</div>
        </div>
      `;
    })
    .join("");

  renderPembahasanList();
}

function renderPembahasanList() {
  const res = state.lastResult;
  if (!res) return;
  const list = $("pembahasan-list");
  list.innerHTML = "";

  const rf = state.reviewFilter;
  let renderedCount = 0;

  res.questions.forEach((q, idx) => {
    const userAns = res.answers[idx] || null;
    const isCorrect =
      q.subtest === "TKP"
        ? userAns !== null && q.skor?.[userAns] === 5
        : userAns === q.kunci;

    let match = true;
    if (rf === "TWK" || rf === "TIU" || rf === "TKP") match = q.subtest === rf;
    else if (rf === "wrong") match = userAns !== null && !isCorrect;
    else if (rf === "empty") match = userAns === null;
    if (!match) return;

    renderedCount++;
    const userPts =
      !userAns
        ? 0
        : q.subtest === "TKP"
        ? q.skor?.[userAns] || 0
        : userAns === q.kunci
        ? 5
        : 0;

    const statusBadge =
      userAns === null
        ? `<span class="pill pill-warn">Tidak Dijawab (0 poin)</span>`
        : q.subtest === "TKP"
        ? `<span class="pill ${userPts >= 4 ? "pill-success" : "pill-info"}">Jawaban Anda: ${userAns} (Skor ${userPts}/5)</span>`
        : userAns === q.kunci
        ? `<span class="pill pill-success">Benar: ${userAns} (+5 poin)</span>`
        : `<span class="pill pill-danger">Salah: ${userAns} • Kunci: ${q.kunci}</span>`;

    const hasSvgOpts = LETTERS.some((l) => isSvgMarkup(q.opsi[l]));

    const optsHtml = LETTERS.map((l) => {
      const optVal = q.opsi[l];
      const isKunci = l === q.kunci;
      const isUserWrong = userAns === l && !isKunci && q.subtest !== "TKP";
      const tkpBadge = q.subtest === "TKP" ? `<span class="pill pill-seed">Skor ${q.skor?.[l]}</span>` : "";
      const mark = isKunci ? "✓ Kunci" : userAns === l ? "Pilihan Anda" : "";

      return `
        <div class="review-opt ${isKunci ? "is-correct" : ""} ${isUserWrong ? "is-user-wrong" : ""}">
          <div style="display:flex;align-items:center;gap:10px;">
            <strong>${l}.</strong>
            ${isSvgMarkup(optVal) ? `<div>${optVal}</div>` : `<span>${escapeHtml(optVal)}</span>`}
          </div>
          <div style="display:flex;align-items:center;gap:6px;flex-shrink:0;">
            ${tkpBadge}
            ${mark ? `<span class="small" style="font-weight:700;">${mark}</span>` : ""}
          </div>
        </div>
      `;
    }).join("");

    const flipNote =
      q.origKunci && q.origKunci !== q.kunci
        ? `\n\nCatatan Auto-Flip Opsi: Pada run ini posisi jawaban terbaik berada di opsi ${q.kunci} (posisi asli bank soal: ${q.origKunci}).`
        : "";
    const linksHtml =
      Array.isArray(q.sumberLinks) && q.sumberLinks.length > 0
        ? `<div class="source-links-row">${q.sumberLinks
            .map(
              (lk) =>
                `<a class="source-link-chip" href="${escapeHtml(lk.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(
                  lk.label
                )} ↗</a>`
            )
            .join("")}</div>`
        : "";
    const sourceHtml = q.sumber
      ? `<div class="review-source-meta"><strong>Sumber &amp; Asal Soal:</strong> ${escapeHtml(q.sumber)}${linksHtml}</div>`
      : "";

    const item = document.createElement("article");
    item.className = "review-item";
    item.innerHTML = `
      <div class="review-head">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <strong>No. ${idx + 1}</strong>
          <span class="subtest-badge subtest-${q.subtest}">${q.subtest}</span>
          <span class="kategori-pill">${escapeHtml(q.kategori)}</span>
          <span class="orig-id-tag">${escapeHtml(q.origId || q.id)}</span>
        </div>
        <div>${statusBadge}</div>
      </div>
      <div class="q-stem" style="margin-bottom:10px;">${escapeHtml(q.soal)}</div>
      ${q.svg ? `<div class="figural-stage">${q.svg}</div>` : ""}
      <div class="review-opts ${hasSvgOpts ? "figural-grid" : ""}">${optsHtml}</div>
      <div class="review-explanation"><strong>Pembahasan:</strong>\n${escapeHtml(q.pembahasan + flipNote)}${sourceHtml}</div>
    `;
    list.appendChild(item);
  });

  if (renderedCount === 0) {
    list.innerHTML = `<div class="muted" style="padding:16px;text-align:center;">Tidak ada soal pada filter ini.</div>`;
  }
}

// ---------------- EVENT WIRING ----------------
function bindEvents() {
  // Header Tabs
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const nav = btn.dataset.nav;
      if (nav === "history") renderHistory();
      else if (nav === "formasi") {
        initFormasiView({
          onSelectTarget: (targetTxt) => {
            state.prefs = getPrefs();
            if ($("cfg-instansi")) $("cfg-instansi").value = targetTxt;
          },
        });
      } else renderDashboard();
      showView(nav);
    });
  });

  // Theme Toggles
  const toggleTheme = () => {
    const next = state.prefs.theme === "dark" ? "light" : "dark";
    state.prefs = savePrefs({ theme: next });
    applyTheme(next);
  };
  $("theme-toggle-btn").addEventListener("click", toggleTheme);
  $("exam-theme-toggle").addEventListener("click", toggleTheme);

  // Resume & Discard Active Session
  $("btn-resume-session").addEventListener("click", async () => {
    const active = loadActiveSession();
    if (!active) return;
    if (active.bankVersion !== BANK_VERSION) {
      let rawQuestions;
      if (active.packageId === "cross") {
        const allPkgs = await fetchAllPackages();
        rawQuestions = sampleCrossPackageQuestions(allPkgs, active.sampleSeed || active.seed);
      } else {
        const pkg = await fetchPackageData(active.packageId);
        rawQuestions = pkg.questions;
      }
      const rebuilt = buildFlippedRun(rawQuestions, {
        mode: active.flipMode,
        shuffleOptions: active.shuffleOptions,
        fixedSeed: active.seed,
      });
      active.questions = rebuilt.questions;
      active.bankVersion = BANK_VERSION;
      saveActiveSession(active);
    }
    state.exam = active;
    state.navFilter = "all";
    enterExamRoom();
  });
  $("btn-discard-session").addEventListener("click", () => {
    clearActiveSession();
    renderDashboard();
  });

  // Cross-package button
  $("btn-start-cross-package").addEventListener("click", () => openPrestartModal("cross"));

  // Package 100 series tabs & filters
  $("pkg-series-tabs")
    ?.querySelectorAll("[data-series]")
    .forEach((btn) => {
      btn.addEventListener("click", () => {
        state.pkgSeries = btn.dataset.series;
        renderDashboard();
      });
    });
  $("pkg-search")?.addEventListener("input", (e) => {
    state.pkgSearch = e.target.value;
    renderDashboard();
  });
  $("pkg-diff-filter")?.addEventListener("change", (e) => {
    state.pkgDifficulty = e.target.value;
    renderDashboard();
  });
  $("pkg-status-filter")?.addEventListener("change", (e) => {
    state.pkgStatus = e.target.value;
    renderDashboard();
  });

  // Prestart modal
  $("btn-close-prestart").addEventListener("click", closePrestartModal);
  $("btn-cancel-prestart").addEventListener("click", closePrestartModal);
  $("prestart-form").addEventListener("submit", startNewExamFromConfig);

  // Exam controls
  $("chk-auto-advance").addEventListener("change", (e) => {
    state.prefs = savePrefs({ autoAdvance: e.target.checked });
  });
  $("btn-font-dec").addEventListener("click", () => applyFontSize((state.prefs.fontSize || 16) - 1));
  $("btn-font-inc").addEventListener("click", () => applyFontSize((state.prefs.fontSize || 16) + 1));

  $("btn-exit-exam").addEventListener("click", () => {
    stopExamTimer();
    if (state.exam) saveActiveSession(state.exam);
    state.exam = null;
    renderDashboard();
    showView("dashboard");
  });

  $("btn-prev-q").addEventListener("click", () => {
    if (state.exam) goToQuestion(state.exam.currentIndex - 1);
  });
  $("btn-save-next").addEventListener("click", () => {
    if (!state.exam) return;
    if (state.exam.currentIndex < state.exam.questions.length - 1) {
      goToQuestion(state.exam.currentIndex + 1);
    } else {
      openFinishModal();
    }
  });
  $("btn-flag-q").addEventListener("click", toggleFlagCurrent);
  $("btn-clear-q").addEventListener("click", clearCurrentAnswer);
  $("btn-finish-exam").addEventListener("click", openFinishModal);

  $("btn-cancel-finish").addEventListener("click", closeFinishModal);
  $("btn-confirm-finish").addEventListener("click", finalizeExam);

  // Nav filters
  $("nav-filter-tabs").querySelectorAll(".filter-chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      state.navFilter = chip.dataset.filter;
      $("nav-filter-tabs").querySelectorAll(".filter-chip").forEach((c) => c.classList.remove("active"));
      chip.classList.add("active");
      renderNavGrid();
    });
  });

  // Mobile nav drawer
  $("btn-mobile-nav").addEventListener("click", () => $("nav-pane").classList.add("open"));
  $("btn-toggle-drawer").addEventListener("click", () => $("nav-pane").classList.remove("open"));

  // Result view actions
  $("btn-back-dashboard").addEventListener("click", () => {
    renderDashboard();
    showView("dashboard");
  });
  $("btn-print-result").addEventListener("click", () => window.print());
  $("btn-rerun-flipped").addEventListener("click", () => {
    if (!state.lastResult) return;
    openPrestartModal(state.lastResult.packageId);
  });

  $("review-filter-tabs").querySelectorAll(".filter-chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      state.reviewFilter = chip.dataset.rfilter;
      $("review-filter-tabs").querySelectorAll(".filter-chip").forEach((c) => c.classList.remove("active"));
      chip.classList.add("active");
      renderPembahasanList();
    });
  });

  // Keyboard shortcuts (hidden admin shortcut outside exam + exam shortcuts)
  document.addEventListener("keydown", (e) => {
    if (!$("modal-finish").classList.contains("hidden")) return;
    if (!$("modal-prestart").classList.contains("hidden")) return;
    if (e.target && ["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName)) return;

    if (!state.exam && e.ctrlKey && e.shiftKey && e.key.toUpperCase() === "L") {
      e.preventDefault();
      state.adminLoginError = "";
      renderHistory();
      showView("history");
      return;
    }

    if (!state.exam) return;

    const k = e.key.toUpperCase();
    const mapNum = { "1": "A", "2": "B", "3": "C", "4": "D", "5": "E" };
    if (LETTERS.includes(k)) {
      e.preventDefault();
      selectOption(k);
    } else if (mapNum[k]) {
      e.preventDefault();
      selectOption(mapNum[k]);
    } else if (e.key === "ArrowLeft") {
      e.preventDefault();
      goToQuestion(state.exam.currentIndex - 1);
    } else if (e.key === "ArrowRight") {
      e.preventDefault();
      goToQuestion(state.exam.currentIndex + 1);
    } else if (k === "R") {
      e.preventDefault();
      toggleFlagCurrent();
    }
  });
}

async function init() {
  applyTheme(state.prefs.theme || "light");
  applyFontSize(state.prefs.fontSize || 16);
  purgeClientHistoryCache();
  bindEvents();
  const wantsAdmin = new URLSearchParams(window.location.search).get("admin") === "1";
  try {
    const [, sessionRes] = await Promise.all([fetchManifest(), checkAdminSession()]);
    state.isAdmin = Boolean(sessionRes?.authenticated);
    state.adminConfigured = sessionRes?.configured !== false;
    applyAdminUiVisibility();
    if (state.isAdmin) {
      await loadAdminHistoryFromServer();
    }
    renderDashboard();
    if (wantsAdmin) {
      renderHistory();
      showView("history");
    }
  } catch (err) {
    $("packages-grid").innerHTML = `<div class="card" style="color:var(--danger);">Gagal memuat data soal: ${escapeHtml(
      err.message
    )}</div>`;
  }
}

init();
