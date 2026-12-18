// Riwayat & Analisis Nilai Dashboard (KPI, Trend SVG, Sub-Materi Diagnosis, 100-Paket Heatmap)

const analyticsUiState = {
  peserta: "",
  scope: "all", // all | last10 | last25 | passed | failed
  chartMode: "total", // total | subtest
  masterySort: "weakest", // weakest | subtest
  showAllRows: false,
};

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function fmtDate(iso) {
  if (!iso) return "—";
  return new Date(iso).toLocaleString("id-ID", {
    dateStyle: "medium",
    timeStyle: "short",
  });
}

function fmtShortDate(iso) {
  if (!iso) return "";
  return new Date(iso).toLocaleDateString("id-ID", { day: "2-digit", month: "short" });
}

function formatDurationMinutes(sec) {
  if (sec === null || sec === undefined) return "Tanpa batas";
  const m = Math.floor(sec / 60);
  const s = Math.round(sec % 60);
  return `${m}m ${String(s).padStart(2, "0")}d`;
}

function filterHistory(allHistory) {
  let list = allHistory.slice();
  if (analyticsUiState.peserta) {
    const target = analyticsUiState.peserta.toLowerCase();
    list = list.filter((it) => (it.identity?.nama || "").trim().toLowerCase() === target);
  }
  if (analyticsUiState.scope === "passed") {
    list = list.filter((it) => it.passed);
  } else if (analyticsUiState.scope === "failed") {
    list = list.filter((it) => !it.passed);
  } else if (analyticsUiState.scope === "last10") {
    list = list.slice(0, 10);
  } else if (analyticsUiState.scope === "last25") {
    list = list.slice(0, 25);
  }
  return list;
}

function computeAnalyticsMetrics(items, totalPackages = 100) {
  const count = items.length;
  const totals = items.map((it) => Number(it.scores?.total || 0));
  const twks = items.map((it) => Number(it.scores?.twk || 0));
  const tius = items.map((it) => Number(it.scores?.tiu || 0));
  const tkps = items.map((it) => Number(it.scores?.tkp || 0));

  const sum = (arr) => arr.reduce((a, b) => a + b, 0);
  const avg = (arr) => (arr.length ? sum(arr) / arr.length : 0);

  const avgTotal = avg(totals);
  const avgTwk = avg(twks);
  const avgTiu = avg(tius);
  const avgTkp = avg(tkps);
  const maxTotal = count ? Math.max(...totals) : 0;
  const minTotal = count ? Math.min(...totals) : 0;
  const passCount = items.filter((it) => it.passed).length;
  const passRate = count ? Math.round((passCount / count) * 100) : 0;

  const uniquePackages = new Set(
    items.map((it) => it.packageId).filter((pid) => pid && pid !== "cross")
  ).size;

  // Trend delta: chronological recent half vs earlier half
  let deltaTotal = null;
  if (count >= 2) {
    const chron = items.slice().reverse();
    const mid = Math.floor(chron.length / 2);
    const earlyAvg = avg(chron.slice(0, mid).map((x) => Number(x.scores?.total || 0)));
    const recentAvg = avg(chron.slice(mid).map((x) => Number(x.scores?.total || 0)));
    deltaTotal = Math.round(recentAvg - earlyAvg);
  }

  const timedSecs = items
    .map((it) => it.durationUsedSeconds)
    .filter((s) => s !== null && s !== undefined && Number.isFinite(Number(s)) && Number(s) > 0);
  const avgDurationSec = timedSecs.length ? Math.round(avg(timedSecs)) : null;

  // Category mastery aggregation
  const catAgg = {};
  for (const it of items) {
    const cats = it.scores?.categories || [];
    for (const c of cats) {
      const key = `${c.subtest}::${c.kategori}`;
      if (!catAgg[key]) {
        catAgg[key] = {
          subtest: c.subtest,
          kategori: c.kategori,
          score: 0,
          maxScore: 0,
          questions: 0,
          attempts: 0,
        };
      }
      catAgg[key].score += Number(c.score || 0);
      catAgg[key].maxScore += Number(c.maxScore || 0);
      catAgg[key].questions += Number(c.count || 0);
      catAgg[key].attempts += 1;
    }
  }
  const categories = Object.values(catAgg).map((c) => ({
    ...c,
    pct: c.maxScore > 0 ? Math.round((c.score / c.maxScore) * 100) : 0,
  }));

  return {
    count,
    totalPackages,
    uniquePackages,
    avgTotal: Math.round(avgTotal),
    avgTwk: Math.round(avgTwk),
    avgTiu: Math.round(avgTiu),
    avgTkp: Math.round(avgTkp),
    maxTotal,
    minTotal,
    passCount,
    passRate,
    deltaTotal,
    avgDurationSec,
    categories,
  };
}

function renderTrendChartSvg(items) {
  if (items.length === 0) {
    return `<div class="muted" style="padding:24px;text-align:center;">Belum ada data pada filter ini untuk digambar ke grafik tren.</div>`;
  }

  // Chronological oldest -> newest, max 40 points
  const chron = items.slice().reverse().slice(-40);
  const w = 780;
  const h = 250;
  const padL = 46;
  const padR = 24;
  const padT = 20;
  const padB = 34;
  const plotW = w - padL - padR;
  const plotH = h - padT - padB;

  const xAt = (idx) => {
    if (chron.length === 1) return padL + plotW / 2;
    return padL + (idx / (chron.length - 1)) * plotW;
  };

  if (analyticsUiState.chartMode === "total") {
    const maxY = 550;
    const yAt = (val) => padT + plotH - (Math.max(0, Math.min(maxY, val)) / maxY) * plotH;
    const yTicks = [0, 150, 311, 400, 550];

    const gridLines = yTicks
      .map((v) => {
        const y = yAt(v).toFixed(1);
        const isPg = v === 311;
        const isSafe = v === 400;
        const stroke = isPg ? "#b45309" : isSafe ? "#15803d" : "var(--border)";
        const dash = isPg || isSafe ? 'stroke-dasharray="5 4"' : 'stroke-dasharray="2 4"';
        const tag = isPg ? " (PG 311)" : isSafe ? " (Aman 400)" : "";
        return `
          <line x1="${padL}" y1="${y}" x2="${w - padR}" y2="${y}" stroke="${stroke}" stroke-width="${isPg || isSafe ? 1.4 : 1}" ${dash} opacity="0.7"/>
          <text x="${padL - 8}" y="${Number(y) + 4}" text-anchor="end" font-size="11" fill="var(--muted)">${v}</text>
          ${tag ? `<text x="${w - padR}" y="${Number(y) - 4}" text-anchor="end" font-size="10" font-weight="700" fill="${stroke}">${tag.trim()}</text>` : ""}
        `;
      })
      .join("");

    const pts = chron.map((it, idx) => {
      const val = Number(it.scores?.total || 0);
      return {
        x: xAt(idx),
        y: yAt(val),
        val,
        it,
        idx,
      };
    });

    const polyline = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
    const areaPath =
      pts.length > 1
        ? `M ${pts[0].x.toFixed(1)} ${yAt(0).toFixed(1)} L ${pts
            .map((p) => `${p.x.toFixed(1)} ${p.y.toFixed(1)}`)
            .join(" L ")} L ${pts[pts.length - 1].x.toFixed(1)} ${yAt(0).toFixed(1)} Z`
        : "";

    const circles = pts
      .map((p) => {
        const col = p.it.passed ? "#16a34a" : "#dc2626";
        const label = `${p.it.title} • ${p.val}/550 (${p.it.passed ? "Lulus PG" : "Belum Lulus PG"}) • ${fmtShortDate(
          p.it.finishedAt
        )}`;
        return `
          <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="5" fill="${col}" stroke="var(--surface)" stroke-width="2">
            <title>${esc(label)}</title>
          </circle>
          <text x="${p.x.toFixed(1)}" y="${(p.y - 9).toFixed(1)}" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">${p.val}</text>
        `;
      })
      .join("");

    const xLabels = pts
      .filter((_, idx) => chron.length <= 10 || idx === 0 || idx === chron.length - 1 || idx % Math.ceil(chron.length / 8) === 0)
      .map(
        (p) =>
          `<text x="${p.x.toFixed(1)}" y="${h - 10}" text-anchor="middle" font-size="10" fill="var(--muted)">#${p.idx + 1} (${esc(
            fmtShortDate(p.it.finishedAt)
          )})</text>`
      )
      .join("");

    return `
      <svg viewBox="0 0 ${w} ${h}" class="trend-svg" role="img" aria-label="Grafik Tren Skor Total SKD">
        ${gridLines}
        ${areaPath ? `<path d="${areaPath}" fill="var(--primary)" opacity="0.10"/>` : ""}
        ${pts.length > 1 ? `<polyline fill="none" stroke="var(--primary)" stroke-width="2.6" points="${polyline}"/>` : ""}
        ${circles}
        ${xLabels}
      </svg>
    `;
  }

  // Subtest mode (TWK, TIU, TKP)
  const maxY = 225;
  const yAt = (val) => padT + plotH - (Math.max(0, Math.min(maxY, val)) / maxY) * plotH;
  const refs = [
    { val: 65, label: "PG TWK 65", color: "#2563eb" },
    { val: 80, label: "PG TIU 80", color: "#0d9488" },
    { val: 166, label: "PG TKP 166", color: "#d97706" },
  ];
  const gridLines = [0, 50, 100, 150, 200, 225]
    .map((v) => {
      const y = yAt(v).toFixed(1);
      return `
        <line x1="${padL}" y1="${y}" x2="${w - padR}" y2="${y}" stroke="var(--border)" stroke-width="1" stroke-dasharray="2 4" opacity="0.7"/>
        <text x="${padL - 8}" y="${Number(y) + 4}" text-anchor="end" font-size="11" fill="var(--muted)">${v}</text>
      `;
    })
    .join("");

  const refLines = refs
    .map((r) => {
      const y = yAt(r.val).toFixed(1);
      return `
        <line x1="${padL}" y1="${y}" x2="${w - padR}" y2="${y}" stroke="${r.color}" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.75"/>
        <text x="${w - padR}" y="${Number(y) - 3}" text-anchor="end" font-size="9.5" font-weight="700" fill="${r.color}">${r.label}</text>
      `;
    })
    .join("");

  const series = [
    { key: "twk", label: "TWK", color: "#2563eb" },
    { key: "tiu", label: "TIU", color: "#0d9488" },
    { key: "tkp", label: "TKP", color: "#d97706" },
  ];

  const linesSvg = series
    .map((s) => {
      const pts = chron.map((it, idx) => ({
        x: xAt(idx),
        y: yAt(Number(it.scores?.[s.key] || 0)),
        val: Number(it.scores?.[s.key] || 0),
        it,
      }));
      const poly = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
      const dots = pts
        .map(
          (p) => `
          <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4" fill="${s.color}" stroke="var(--surface)" stroke-width="1.5">
            <title>${esc(`${s.label}: ${p.val} (${p.it.title})`)}</title>
          </circle>
        `
        )
        .join("");
      return `${pts.length > 1 ? `<polyline fill="none" stroke="${s.color}" stroke-width="2.2" points="${poly}"/>` : ""}${dots}`;
    })
    .join("");

  return `
    <div class="trend-legend">
      <span><i class="dot" style="background:#2563eb;"></i> TWK (Maks 150 • PG 65)</span>
      <span><i class="dot" style="background:#0d9488;"></i> TIU (Maks 175 • PG 80)</span>
      <span><i class="dot" style="background:#d97706;"></i> TKP (Maks 225 • PG 166)</span>
    </div>
    <svg viewBox="0 0 ${w} ${h}" class="trend-svg" role="img" aria-label="Grafik Tren Subtes TWK TIU TKP">
      ${gridLines}
      ${refLines}
      ${linesSvg}
    </svg>
  `;
}

function renderHeatmap(manifest, allHistory) {
  const packages = manifest?.packages || [];
  if (packages.length === 0) return "";

  const statsMap = {};
  for (const it of allHistory) {
    if (!it.packageId || it.packageId === "cross") continue;
    if (!statsMap[it.packageId]) {
      statsMap[it.packageId] = { runs: 0, best: 0, passedAny: false };
    }
    const st = statsMap[it.packageId];
    st.runs += 1;
    st.best = Math.max(st.best, Number(it.scores?.total || 0));
    if (it.passed) st.passedAny = true;
  }

  return `
    <div class="heatmap-grid">
      ${packages
        .map((pkg, idx) => {
          const st = statsMap[pkg.id];
          const cls = !st ? "is-untried" : st.passedAny ? "is-passed" : "is-tried";
          const tip = st
            ? `${pkg.code}: ${pkg.title} — ${st.runs}× dicoba, Terbaik ${st.best}/550 (${st.passedAny ? "Lulus PG" : "Belum Lulus PG"})`
            : `${pkg.code}: ${pkg.title} — Belum pernah dicoba`;
          return `<button type="button" class="heatmap-tile ${cls}" data-heat-pkg="${esc(pkg.id)}" title="${esc(tip)}">${String(
            idx + 1
          ).padStart(2, "0")}</button>`;
        })
        .join("")}
    </div>
  `;
}

export function renderAdminLoginView({
  configured = true,
  errorMessage = "",
  isSubmitting = false,
  onLogin,
  onBackToDashboard,
}) {
  const root = document.getElementById("history-analytics-root");
  if (!root) return;

  root.innerHTML = `
    <div class="admin-login-wrap">
      <div class="card admin-login-card">
        <span class="pill pill-admin">🔐 Akses Terbatas Khusus Admin</span>
        <h2>Login Panel Riwayat &amp; Analisis Nilai</h2>
        <p class="muted small" style="margin-top:0;">
          Riwayat tryout seluruh peserta tersimpan aman di server dan tidak dapat dilihat oleh pengguna umum.
          Masukkan password admin untuk memeriksa, menganalisis, atau mengekspor riwayat.
        </p>

        ${
          !configured
            ? `<div class="admin-error-box">Password admin (<code>HISTORY_ADMIN_PASSWORD</code>) belum dikonfigurasi pada server.</div>`
            : ""
        }
        ${errorMessage ? `<div class="admin-error-box" id="admin-login-error">${esc(errorMessage)}</div>` : ""}

        <form id="admin-login-form" class="prestart-form" style="margin-top:14px;">
          <div class="form-group">
            <label for="admin-password-input">Password Admin</label>
            <input
              type="password"
              id="admin-password-input"
              required
              autocomplete="current-password"
              placeholder="Masukkan password admin..."
              ${!configured || isSubmitting ? "disabled" : ""}
            />
          </div>
          <div style="display:flex;gap:8px;justify-content:flex-end;margin-top:14px;">
            <button type="button" id="btn-admin-back" class="btn btn-ghost">← Kembali</button>
            <button type="submit" id="btn-admin-submit" class="btn btn-primary" ${
              !configured || isSubmitting ? "disabled" : ""
            }>
              ${isSubmitting ? "Memeriksa..." : "Masuk Admin →"}
            </button>
          </div>
        </form>
      </div>
    </div>
  `;

  document.getElementById("btn-admin-back")?.addEventListener("click", () => {
    if (typeof onBackToDashboard === "function") onBackToDashboard();
  });

  const input = document.getElementById("admin-password-input");
  if (input && configured && !isSubmitting) {
    setTimeout(() => input.focus(), 30);
  }

  document.getElementById("admin-login-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const pw = input?.value || "";
    if (!pw || typeof onLogin !== "function") return;
    await onLogin(pw);
  });
}

export function renderAnalyticsView({
  manifest,
  history,
  serverSynced,
  historyBackend = "file",
  onOpenReview,
  onDeleteEntry,
  onClearAll,
  onRefresh,
  onLogout,
  onStartPackage,
  onRerender,
}) {
  const root = document.getElementById("history-analytics-root");
  if (!root) return;

  const allHistory = Array.isArray(history) ? history : [];
  const participants = [
    ...new Set(allHistory.map((it) => (it.identity?.nama || "").trim()).filter(Boolean)),
  ].sort((a, b) => a.localeCompare(b, "id"));

  if (analyticsUiState.peserta && !participants.some((p) => p.toLowerCase() === analyticsUiState.peserta.toLowerCase())) {
    analyticsUiState.peserta = "";
  }

  const filtered = filterHistory(allHistory);
  const totalPackages = manifest?.packages?.length || 100;
  const m = computeAnalyticsMetrics(filtered, totalPackages);

  const pesertaQuery = analyticsUiState.peserta
    ? `?peserta=${encodeURIComponent(analyticsUiState.peserta)}`
    : "";

  const gapBadge = (val, pg) => {
    if (m.count === 0) return `<span class="muted small">PG ${pg}</span>`;
    const diff = val - pg;
    const sign = diff >= 0 ? "+" : "";
    return `<span class="pill ${diff >= 0 ? "pill-success" : "pill-danger"}">${sign}${diff} vs PG ${pg}</span>`;
  };

  const sortedCats = m.categories.slice().sort((a, b) => {
    if (analyticsUiState.masterySort === "subtest") {
      const order = { TWK: 1, TIU: 2, TKP: 3 };
      return (order[a.subtest] || 9) - (order[b.subtest] || 9) || a.kategori.localeCompare(b.kategori);
    }
    return a.pct - b.pct || a.kategori.localeCompare(b.kategori);
  });

  const weakest3 = m.categories.slice().sort((a, b) => a.pct - b.pct).slice(0, 3);
  const strongest3 = m.categories.slice().sort((a, b) => b.pct - a.pct).slice(0, 3);

  const visibleRows = analyticsUiState.showAllRows ? filtered : filtered.slice(0, 25);

  const syncBadgeLabel = !serverSynced
    ? "○ Mode Cache Lokal"
    : historyBackend === "supabase"
    ? "● Tersimpan di Cloud (Supabase)"
    : historyBackend === "upstash"
    ? "● Tersimpan di Cloud (Upstash)"
    : "● Tersimpan di Server (data/tryout_history.json)";

  root.innerHTML = `
    <div class="section-head">
      <div>
        <h2>Riwayat &amp; Analisis Nilai SKD</h2>
        <p class="muted">Rekaman nilai tersimpan permanen untuk melacak tren skor, gap Passing Grade, kekuatan &amp; kelemahan per sub-materi, serta progres 100 paket.</p>
      </div>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
        <span class="pill pill-admin">🔐 Mode Admin</span>
        <span class="pill ${serverSynced ? "pill-success" : "pill-warn"}">
          ${syncBadgeLabel}
        </span>
        <button type="button" id="an-refresh" class="btn btn-secondary btn-sm">Muat Ulang</button>
        <a href="./api/history/export/csv${pesertaQuery}" class="btn btn-primary btn-sm">Unduh CSV (Excel) ↓</a>
        <a href="./api/history/export/json${pesertaQuery}" class="btn btn-secondary btn-sm">Backup JSON ↓</a>
        <button type="button" id="an-clear-all" class="btn btn-danger-outline btn-sm" ${allHistory.length === 0 ? "disabled" : ""}>Hapus Semua</button>
        <button type="button" id="an-logout" class="btn btn-ghost btn-sm">Keluar Admin</button>
      </div>
    </div>

    <div class="card analytics-toolbar">
      <div class="form-group">
        <label for="an-filter-peserta">Filter Peserta</label>
        <select id="an-filter-peserta">
          <option value="">Semua Peserta (${allHistory.length} run)</option>
          ${participants
            .map(
              (p) =>
                `<option value="${esc(p)}" ${
                  analyticsUiState.peserta.toLowerCase() === p.toLowerCase() ? "selected" : ""
                }>${esc(p)}</option>`
            )
            .join("")}
        </select>
      </div>
      <div class="form-group">
        <label for="an-filter-scope">Cakupan Analisis</label>
        <select id="an-filter-scope">
          <option value="all" ${analyticsUiState.scope === "all" ? "selected" : ""}>Semua Riwayat</option>
          <option value="last10" ${analyticsUiState.scope === "last10" ? "selected" : ""}>10 Run Terakhir</option>
          <option value="last25" ${analyticsUiState.scope === "last25" ? "selected" : ""}>25 Run Terakhir</option>
          <option value="passed" ${analyticsUiState.scope === "passed" ? "selected" : ""}>Hanya Lulus PG</option>
          <option value="failed" ${analyticsUiState.scope === "failed" ? "selected" : ""}>Belum Lulus PG</option>
        </select>
      </div>
    </div>

    ${
      allHistory.length === 0
        ? `
      <div class="card">
        <p class="muted" style="margin:0;">Belum ada riwayat tryout selesai. Selesaikan minimal 1 paket dari 100 paket tersedia untuk mulai melihat grafik tren nilai, diagnosis kelemahan sub-materi, dan peta progres 100 paket.</p>
      </div>
    `
        : `
      <section class="kpi-grid">
        <div class="kpi-card">
          <span class="stat-label">Total Tryout &amp; Cakupan</span>
          <strong class="kpi-value">${m.count} <span class="muted small">Run</span></strong>
          <span class="stat-note">${m.uniquePackages} / ${m.totalPackages} Paket Unik Dicoba</span>
        </div>
        <div class="kpi-card">
          <span class="stat-label">Rata-rata Skor Total</span>
          <strong class="kpi-value">${m.avgTotal} <span class="muted small">/ 550</span></strong>
          <span class="stat-note">${
            m.deltaTotal === null
              ? "Butuh ≥ 2 run untuk tren"
              : m.deltaTotal >= 0
              ? `Tren naik +${m.deltaTotal} poin`
              : `Tren turun ${m.deltaTotal} poin`
          }</span>
        </div>
        <div class="kpi-card">
          <span class="stat-label">Skor Terbaik / Terendah</span>
          <strong class="kpi-value">${m.maxTotal} <span class="muted small">/ 550</span></strong>
          <span class="stat-note">Terendah: ${m.minTotal}/550</span>
        </div>
        <div class="kpi-card">
          <span class="stat-label">Kelulusan Passing Grade</span>
          <strong class="kpi-value">${m.passRate}%</strong>
          <span class="stat-note">${m.passCount} dari ${m.count} Run Lulus PG</span>
        </div>
        <div class="kpi-card">
          <span class="stat-label">Rata-rata Subtes vs PG Umum</span>
          <div class="kpi-subtests">
            <div><strong>TWK ${m.avgTwk}</strong> ${gapBadge(m.avgTwk, 65)}</div>
            <div><strong>TIU ${m.avgTiu}</strong> ${gapBadge(m.avgTiu, 80)}</div>
            <div><strong>TKP ${m.avgTkp}</strong> ${gapBadge(m.avgTkp, 166)}</div>
          </div>
        </div>
        <div class="kpi-card">
          <span class="stat-label">Rata-rata Durasi Ujian</span>
          <strong class="kpi-value">${m.avgDurationSec ? `${Math.round(m.avgDurationSec / 60)} mnt` : "—"}</strong>
          <span class="stat-note">${
            m.avgDurationSec ? `${(m.avgDurationSec / 110).toFixed(1)} detik / soal` : "Belum ada data durasi"
          }</span>
        </div>
      </section>

      <section class="card">
        <div class="card-head">
          <div>
            <h3>Grafik Tren Perkembangan Nilai</h3>
            <p class="muted small">Menampilkan hingga 40 run terakhir secara kronologis beserta garis acuan Passing Grade Umum.</p>
          </div>
          <div style="display:flex;gap:6px;">
            <button type="button" class="filter-chip ${analyticsUiState.chartMode === "total" ? "active" : ""}" data-chart-mode="total">Total SKD (0–550)</button>
            <button type="button" class="filter-chip ${analyticsUiState.chartMode === "subtest" ? "active" : ""}" data-chart-mode="subtest">Per Subtes (TWK/TIU/TKP)</button>
          </div>
        </div>
        <div class="trend-chart-wrap">
          ${renderTrendChartSvg(filtered)}
        </div>
      </section>

      <section class="card">
        <div class="card-head">
          <div>
            <h3>Analisis Penguasaan 20 Sub-Materi (Agregat Riwayat)</h3>
            <p class="muted small">Menghitung persentase penguasaan gabungan dari seluruh percobaan pada filter aktif.</p>
          </div>
          <div style="display:flex;gap:6px;">
            <button type="button" class="filter-chip ${analyticsUiState.masterySort === "weakest" ? "active" : ""}" data-msort="weakest">Terlemah Dulu</button>
            <button type="button" class="filter-chip ${analyticsUiState.masterySort === "subtest" ? "active" : ""}" data-msort="subtest">Urut Subtes</button>
          </div>
        </div>

        <div class="diagnosis-grid">
          <div class="diagnosis-card weak">
            <strong>🎯 Prioritas Belajar (3 Sub-Materi Terlemah)</strong>
            <ul>
              ${weakest3
                .map(
                  (c) =>
                    `<li><span><strong>${esc(c.kategori)}</strong> (${esc(c.subtest)})</span> <span class="pill pill-danger">${c.pct}%</span></li>`
                )
                .join("")}
            </ul>
          </div>
          <div class="diagnosis-card strong">
            <strong>💪 Kekuatan Utama (3 Sub-Materi Terkuat)</strong>
            <ul>
              ${strongest3
                .map(
                  (c) =>
                    `<li><span><strong>${esc(c.kategori)}</strong> (${esc(c.subtest)})</span> <span class="pill pill-success">${c.pct}%</span></li>`
                )
                .join("")}
            </ul>
          </div>
        </div>

        <div class="mastery-list">
          ${sortedCats
            .map((c) => {
              const barCls = c.pct >= 80 ? "pass" : c.pct >= 60 ? "warn" : "fail";
              return `
                <div class="mastery-row">
                  <div class="mastery-meta">
                    <span class="subtest-badge subtest-${esc(c.subtest)}">${esc(c.subtest)}</span>
                    <strong>${esc(c.kategori)}</strong>
                  </div>
                  <div class="mastery-bar-wrap">
                    <div class="progress-track" style="margin:0;">
                      <div class="progress-fill ${barCls}" style="width:${c.pct}%"></div>
                    </div>
                  </div>
                  <div class="mastery-pct">
                    <strong>${c.pct}%</strong> <span class="muted small">(${c.score}/${c.maxScore} • ${c.questions} soal)</span>
                  </div>
                </div>
              `;
            })
            .join("")}
        </div>
      </section>
    `
    }

    <section class="card">
      <div class="card-head">
        <div>
          <h3>Peta Progres 100 Paket Tryout</h3>
          <p class="muted small">Klik nomor paket mana saja untuk langsung membuka konfigurasi &amp; memulai simulasi.</p>
        </div>
        <div class="heatmap-legend">
          <span><i class="dot dot-empty"></i> Belum Dicoba</span>
          <span><i class="dot" style="background:var(--danger);"></i> Dicoba (Belum PG)</span>
          <span><i class="dot dot-answered"></i> Lulus PG</span>
        </div>
      </div>
      ${renderHeatmap(manifest, filtered.length ? filtered : allHistory)}
    </section>

    <section class="card">
      <div class="card-head">
        <div>
          <h3>Daftar Riwayat Tryout (${filtered.length})</h3>
          <p class="muted small">Klik Pembahasan untuk membuka review soal sesuai urutan Auto-Flip &amp; Seed run tersebut.</p>
        </div>
      </div>
      <div class="history-container">
        ${
          visibleRows.length === 0
            ? `<div class="muted" style="padding:12px 0;">Tidak ada riwayat pada filter saat ini.</div>`
            : visibleRows
                .map((item) => {
                  const durStr = formatDurationMinutes(item.durationUsedSeconds);
                  return `
                    <div class="history-row">
                      <div>
                        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                          <strong>${esc(item.title)}</strong>
                          <span class="pill pill-seed">Run #${item.runNumber} • Seed #${esc(item.seedHex)}</span>
                          <span class="pill ${item.passed ? "pill-success" : "pill-danger"}">
                            ${item.passed ? "LULUS PG" : "BELUM LULUS PG"}
                          </span>
                        </div>
                        <div class="muted small" style="margin-top:4px;">
                          ${item.identity?.nama ? `Peserta: <strong>${esc(item.identity.nama)}</strong> • ` : ""}${esc(
                    fmtDate(item.finishedAt)
                  )} • Durasi: ${esc(durStr)} • Formasi ${esc(item.formasi)}
                        </div>
                      </div>
                      <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
                        <div style="text-align:right;margin-right:4px;">
                          <strong style="font-size:1.15rem;">${item.scores?.total ?? 0}/550</strong>
                          <div class="muted small">TWK ${item.scores?.twk ?? 0} • TIU ${item.scores?.tiu ?? 0} • TKP ${item.scores?.tkp ?? 0}</div>
                        </div>
                        <button type="button" class="btn btn-secondary btn-sm" data-open-hist-id="${esc(item.id)}">Pembahasan</button>
                        <button type="button" class="btn btn-ghost btn-sm" data-del-hist-id="${esc(item.id)}" title="Hapus entri ini">✕</button>
                      </div>
                    </div>
                  `;
                })
                .join("")
        }
      </div>
      ${
        filtered.length > visibleRows.length
          ? `<div style="margin-top:14px;text-align:center;">
              <button type="button" id="an-show-more" class="btn btn-secondary btn-sm">Tampilkan Semua (${filtered.length} Riwayat)</button>
            </div>`
          : ""
      }
    </section>
  `;

  // Bind UI events
  const selPeserta = document.getElementById("an-filter-peserta");
  if (selPeserta) {
    selPeserta.addEventListener("change", (e) => {
      analyticsUiState.peserta = e.target.value;
      onRerender();
    });
  }
  const selScope = document.getElementById("an-filter-scope");
  if (selScope) {
    selScope.addEventListener("change", (e) => {
      analyticsUiState.scope = e.target.value;
      onRerender();
    });
  }
  root.querySelectorAll("[data-chart-mode]").forEach((btn) => {
    btn.addEventListener("click", () => {
      analyticsUiState.chartMode = btn.dataset.chartMode;
      onRerender();
    });
  });
  root.querySelectorAll("[data-msort]").forEach((btn) => {
    btn.addEventListener("click", () => {
      analyticsUiState.masterySort = btn.dataset.msort;
      onRerender();
    });
  });
  root.querySelectorAll("[data-heat-pkg]").forEach((btn) => {
    btn.addEventListener("click", () => {
      onStartPackage(btn.dataset.heatPkg);
    });
  });
  root.querySelectorAll("[data-open-hist-id]").forEach((btn) => {
    btn.addEventListener("click", () => {
      onOpenReview(btn.dataset.openHistId);
    });
  });
  root.querySelectorAll("[data-del-hist-id]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      if (!window.confirm("Hapus catatan hasil tryout ini?")) return;
      await onDeleteEntry(btn.dataset.delHistId);
    });
  });
  const showMoreBtn = document.getElementById("an-show-more");
  if (showMoreBtn) {
    showMoreBtn.addEventListener("click", () => {
      analyticsUiState.showAllRows = true;
      onRerender();
    });
  }
  const clearAllBtn = document.getElementById("an-clear-all");
  if (clearAllBtn) {
    clearAllBtn.addEventListener("click", async () => {
      if (!window.confirm("Hapus seluruh riwayat tryout tersimpan di server? Tindakan ini tidak bisa dibatalkan.")) {
        return;
      }
      await onClearAll();
    });
  }
  const refreshBtn = document.getElementById("an-refresh");
  if (refreshBtn && typeof onRefresh === "function") {
    refreshBtn.addEventListener("click", async () => {
      await onRefresh();
    });
  }
  const logoutBtn = document.getElementById("an-logout");
  if (logoutBtn && typeof onLogout === "function") {
    logoutBtn.addEventListener("click", async () => {
      await onLogout();
    });
  }
}
