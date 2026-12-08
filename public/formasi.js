import { getHistory, getPrefs, savePrefs } from "./storage.js";

const formasiState = {
  loaded: false,
  overview: null,
  activeSubtab: "master",
  ringkasanFilter: "",
  masterQuery: {
    q: "",
    smart: true,
    instansi: "",
    jenjang: "",
    jalur: "",
    wilayah: "",
    sort: "relevance",
    page: 1,
    limit: 30,
  },
  rekapQuery: {
    q: "",
    instansi: "",
    page: 1,
    limit: 30,
  },
  onSelectTargetCallback: null,
};

const $ = (id) => document.getElementById(id);

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function fmtInt(n) {
  return Number(n || 0).toLocaleString("id-ID");
}

function getBestUserScore() {
  const hist = getHistory();
  if (!hist || hist.length === 0) return null;
  return Math.max(...hist.map((h) => h.scores?.total || 0));
}

function setTargetInstansi(instansi, jabatan = "") {
  const prefs = getPrefs();
  const targetTxt = jabatan ? `${instansi} — ${jabatan}` : instansi;
  savePrefs({
    identity: {
      ...(prefs.identity || {}),
      instansi: targetTxt,
    },
  });
  if (typeof formasiState.onSelectTargetCallback === "function") {
    formasiState.onSelectTargetCallback(targetTxt);
  }
}

export async function initFormasiView({ onSelectTarget } = {}) {
  formasiState.onSelectTargetCallback = onSelectTarget || null;

  if (!formasiState.loaded) {
    bindFormasiEvents();
    try {
      const res = await fetch("./api/formasi/overview", { cache: "no-store" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      formasiState.overview = await res.json();
      formasiState.loaded = true;
      populateDropdowns();
    } catch (err) {
      $("f-master-results").innerHTML = `<div class="card" style="color:var(--danger);">Gagal memuat data pemetaan formasi: ${esc(
        err.message
      )}</div>`;
      return;
    }
  }

  renderFormasiHeaderStats();
  renderCurrentSubtab();
}

function populateDropdowns() {
  const ov = formasiState.overview;
  if (!ov) return;

  const instOpts =
    `<option value="">Semua 22 Instansi</option>` +
    ov.facets.instansi.map((i) => `<option value="${esc(i)}">${esc(i)}</option>`).join("");
  $("f-master-instansi").innerHTML = instOpts;
  $("f-rekap-instansi").innerHTML = instOpts;

  const jenjOpts =
    `<option value="">Semua Jenjang Pendidikan</option>` +
    ov.facets.jenjangGroups.map((j) => `<option value="${esc(j)}">${esc(j)}</option>`).join("");
  $("f-master-jenjang").innerHTML = jenjOpts;
}

function renderFormasiHeaderStats() {
  const ov = formasiState.overview;
  if (!ov) return;
  const best = getBestUserScore();
  const prefs = getPrefs();
  const currentTarget = prefs.identity?.instansi || "";

  $("f-stat-instansi").textContent = "22";
  $("f-stat-formasi").textContent = fmtInt(ov.totals.totalFormasi);
  $("f-stat-baris").textContent = fmtInt(ov.totals.masterRows);

  const banner = $("formasi-user-benchmark");
  if (best !== null || currentTarget) {
    banner.classList.remove("hidden");
    banner.innerHTML = `
      <div>
        <strong>Bekal Skor Tryout Anda:</strong>
        ${best !== null ? `Skor Tertinggi <span class="pill pill-info">${best} / 550</span>` : "Belum ada riwayat tryout selesai"}
        ${currentTarget ? ` • Target Tujuan Tersimpan: <strong>${esc(currentTarget)}</strong>` : ""}
      </div>
      <span class="muted small">Bandingkan skor Anda dengan kolom Estimasi Target Aman SKD 2026 (+10%) pada tab Ringkasan / Passing Grade.</span>
    `;
  } else {
    banner.classList.add("hidden");
  }
}

function switchSubtab(name) {
  formasiState.activeSubtab = name;
  document.querySelectorAll("[data-fsubtab]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.fsubtab === name);
  });
  ["master", "ringkasan", "pg", "rekap"].forEach((s) => {
    const el = $(`fpanel-${s}`);
    if (el) el.classList.toggle("hidden", s !== name);
  });
  renderCurrentSubtab();
}

function renderCurrentSubtab() {
  const s = formasiState.activeSubtab;
  if (s === "master") loadAndRenderMaster();
  else if (s === "ringkasan") renderRingkasan();
  else if (s === "pg") renderPassingGrade();
  else if (s === "rekap") {
    loadAndRenderRekap();
    renderExtras();
  }
}

function renderRingkasan() {
  const ov = formasiState.overview;
  if (!ov) return;
  const q = formasiState.ringkasanFilter.trim().toLowerCase();
  const best = getBestUserScore();

  const totalRow = ov.ringkasanInstansi.find((r) => r.instansi.startsWith("TOTAL"));
  const agencies = ov.ringkasanInstansi.filter((r) => !r.instansi.startsWith("TOTAL"));

  const filtered = q
    ? agencies.filter((r) =>
        `${r.instansi} ${r.dasar} ${r.polaPenempatan} ${r.targetAman2026} ${r.cutoff2024}`.toLowerCase().includes(q)
      )
    : agencies;

  const container = $("formasi-ringkasan-list");
  if (filtered.length === 0) {
    container.innerHTML = `<div class="card muted">Tidak ada instansi yang cocok dengan pencarian "${esc(q)}".</div>`;
    return;
  }

  let html = filtered
    .map((r) => {
      let scoreBadge = "";
      if (best !== null && r.minSkd2024) {
        const minTarget = Math.ceil(r.minSkd2024 * 1.1);
        const ok = best >= minTarget;
        scoreBadge = `<span class="pill ${ok ? "pill-success" : "pill-warn"}">Skor Anda ${best} vs Min. +10% (${minTarget})</span>`;
      }
      return `
        <article class="instansi-card">
          <div class="instansi-head">
            <div>
              <h4 style="margin:0;font-size:1.08rem;">${esc(r.instansi)}</h4>
              <div class="muted small">${esc(r.dasar)}</div>
            </div>
            <div style="text-align:right;">
              <strong style="font-size:1.25rem;color:var(--primary);">${fmtInt(r.totalResmi)} Formasi</strong>
              <div class="muted small">${fmtInt(r.jabatanUnik)} jabatan • ${fmtInt(r.unitUnik)} unit</div>
            </div>
          </div>

          <div class="pkg-specs" style="margin:8px 0;">
            <span class="spec-chip">Umum: ${fmtInt(r.umum)}</span>
            <span class="spec-chip">Cumlaude: ${fmtInt(r.cumlaude)}</span>
            <span class="spec-chip">Disabilitas: ${fmtInt(r.disabilitas)}</span>
            <span class="spec-chip">Papua: ${fmtInt(r.papua)}</span>
            <span class="spec-chip">Baris Data: ${fmtInt(r.jumlahBaris)}</span>
            ${scoreBadge}
          </div>

          <div class="instansi-metrics">
            <div><strong>Passing Grade 2026:</strong> ${esc(r.pgUmum)}</div>
            <div><strong>Historis Cutoff 2024:</strong> ${esc(r.cutoff2024)}</div>
            <div><strong>Estimasi Target Aman 2026 (+10%):</strong> <span style="color:var(--accent);font-weight:700;">${esc(r.targetAman2026)}</span></div>
            <div><strong>Pola Penempatan:</strong> ${esc(r.polaPenempatan)}</div>
            <div class="muted small"><strong>Sumber PDF:</strong> ${esc(r.sumberFile)}</div>
          </div>

          <div class="instansi-actions">
            <button type="button" class="btn btn-secondary btn-sm" data-browse-inst="${esc(r.instansi)}">
              Lihat Rincian Formasi (${fmtInt(r.jumlahBaris)} baris)
            </button>
            <button type="button" class="btn btn-primary btn-sm" data-pick-inst="${esc(r.instansi)}">
              Jadikan Target Tryout →
            </button>
          </div>
        </article>
      `;
    })
    .join("");

  if (totalRow && !q) {
    html += `
      <article class="instansi-card instansi-total-card">
        <div class="instansi-head">
          <div>
            <h4 style="margin:0;">${esc(totalRow.instansi)}</h4>
            <div class="muted small">${esc(totalRow.polaPenempatan)}</div>
          </div>
          <strong style="font-size:1.3rem;">${fmtInt(totalRow.totalResmi)} Formasi</strong>
        </div>
        <div class="pkg-specs" style="margin-top:8px;">
          <span class="spec-chip">Umum: ${fmtInt(totalRow.umum)}</span>
          <span class="spec-chip">Cumlaude: ${fmtInt(totalRow.cumlaude)}</span>
          <span class="spec-chip">Disabilitas: ${fmtInt(totalRow.disabilitas)}</span>
          <span class="spec-chip">Papua: ${fmtInt(totalRow.papua)}</span>
          <span class="spec-chip">Jabatan Unik: ${fmtInt(totalRow.jabatanUnik)}</span>
          <span class="spec-chip">Unit Unik: ${fmtInt(totalRow.unitUnik)}</span>
        </div>
        <div class="muted small" style="margin-top:8px;">
          <strong>Cutoff Nasional 2024:</strong> ${esc(totalRow.cutoff2024)} • <strong>Target 2026:</strong> ${esc(totalRow.targetAman2026)}
        </div>
      </article>
    `;
  }

  container.innerHTML = html;

  container.querySelectorAll("[data-browse-inst]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const inst = btn.dataset.browseInst;
      formasiState.masterQuery.instansi = inst;
      formasiState.masterQuery.page = 1;
      $("f-master-instansi").value = inst;
      switchSubtab("master");
    });
  });

  container.querySelectorAll("[data-pick-inst]").forEach((btn) => {
    btn.addEventListener("click", () => {
      setTargetInstansi(btn.dataset.pickInst);
      btn.textContent = "Target Tersimpan ✓";
      renderFormasiHeaderStats();
    });
  });
}

async function loadAndRenderMaster() {
  const mq = formasiState.masterQuery;
  const params = new URLSearchParams({
    q: mq.q,
    smart: mq.smart ? "1" : "0",
    instansi: mq.instansi,
    jenjang: mq.jenjang,
    jalur: mq.jalur,
    wilayah: mq.wilayah,
    sort: mq.sort,
    page: String(mq.page),
    limit: String(mq.limit),
  });

  $("f-master-results").innerHTML = `<div class="loading-box">Mencari di antara 21.786 baris formasi...</div>`;
  try {
    const res = await fetch(`./api/formasi/search?${params.toString()}`, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    renderSmartMeta(data.smartMeta);
    renderMasterTable(data);
  } catch (err) {
    $("f-master-results").innerHTML = `<div class="card" style="color:var(--danger);">Gagal memuat data: ${esc(err.message)}</div>`;
  }
}

function renderSmartMeta(smartMeta) {
  const panel = $("f-smart-panel");
  if (!smartMeta) {
    panel.classList.add("hidden");
    panel.innerHTML = "";
    return;
  }

  panel.classList.remove("hidden");
  const clustersTxt =
    smartMeta.detectedClusters && smartMeta.detectedClusters.length > 0
      ? smartMeta.detectedClusters.map((c) => `<span class="pill pill-accent">${esc(c)}</span>`).join(" ")
      : `<span class="pill pill-info">Pencarian Akar Kata Jurusan</span>`;

  const counts = smartMeta.countsByMatchType || {};
  const termsHtml =
    smartMeta.expandedTerms && smartMeta.expandedTerms.length > 0
      ? `<div class="muted small" style="margin-top:6px;">Rumpun kata kunci terkait: ${smartMeta.expandedTerms
          .map((t) => `<code>${esc(t)}</code>`)
          .join(", ")}</div>`
      : "";

  const recsHtml =
    smartMeta.topRecommendations && smartMeta.topRecommendations.length > 0
      ? `
        <div style="margin-top:10px;">
          <strong class="small">Rekomendasi Instansi &amp; Jabatan Paling Familiar untuk Jurusan Anda (Klik untuk Filter):</strong>
          <div class="smart-rec-grid">
            ${smartMeta.topRecommendations
              .map(
                (rec) => `
                <button type="button" class="smart-rec-btn" data-rec-inst="${esc(rec.instansi)}" data-rec-jab="${esc(rec.jabatan)}">
                  <div style="display:flex;justify-content:space-between;gap:6px;align-items:center;">
                    <span class="pill pill-info">${esc(rec.instansi)}</span>
                    <strong style="color:var(--primary);font-size:0.84rem;">${fmtInt(rec.total)} Kursi</strong>
                  </div>
                  <div style="font-weight:700;font-size:0.86rem;">${esc(rec.jabatan)}</div>
                  <div class="muted small">${esc(rec.matchLabel)}</div>
                </button>
              `
              )
              .join("")}
          </div>
        </div>
      `
      : "";

  panel.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <strong>Smart Search Rumpun Ilmu:</strong>
        ${clustersTxt}
      </div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;">
        <span class="pill pill-success">Cocok Langsung: ${fmtInt(counts.exact || 0)}</span>
        <span class="pill pill-info">Rumpun Sejenis: ${fmtInt(counts.rumpun || 0)}</span>
        <span class="pill pill-accent">Jabatan Familiar: ${fmtInt(counts.familiar || 0)}</span>
      </div>
    </div>
    ${termsHtml}
    ${recsHtml}
  `;

  panel.querySelectorAll("[data-rec-inst]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const inst = btn.dataset.recInst;
      const jab = btn.dataset.recJab;
      formasiState.masterQuery.instansi = inst;
      formasiState.masterQuery.q = jab;
      formasiState.masterQuery.page = 1;
      $("f-master-instansi").value = inst;
      $("f-master-q").value = jab;
      loadAndRenderMaster();
    });
  });
}

function renderMasterTable(data) {
  $("f-master-summary").innerHTML = `Ditemukan <strong>${fmtInt(data.totalRows)}</strong> baris rincian • Total <strong>${fmtInt(
    data.totalFormasi
  )}</strong> kursi formasi (Hal ${data.page} / ${data.totalPages})`;

  $("f-master-prev").disabled = data.page <= 1;
  $("f-master-next").disabled = data.page >= data.totalPages;
  $("f-master-page-label").textContent = `Halaman ${data.page} / ${data.totalPages}`;

  const container = $("f-master-results");
  if (!data.rows || data.rows.length === 0) {
    container.innerHTML = `<div class="card muted">Tidak ada formasi yang cocok. Coba ubah kata kunci jurusan, instansi, atau jenjang.</div>`;
    return;
  }

  const savedTarget = getPrefs().identity?.instansi || "";

  container.innerHTML = data.rows
    .map((r) => {
      const matchBadge = r.matchLabel
        ? `<span class="pill ${
            r.matchType === "exact" ? "pill-success" : r.matchType === "rumpun" ? "pill-info" : "pill-accent"
          }">${esc(r.matchLabel)}</span>`
        : "";
      const rowTargetKey = `${r.instansi} — ${r.jabatan}`;
      const isPicked = savedTarget === rowTargetKey;
      return `
        <article class="formasi-row-card">
          <div class="formasi-row-top">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="pill pill-info">${esc(r.instansi)}</span>
              <span class="pill pill-seed">${esc(r.jenjang || r.jenjangGroup)}</span>
              ${matchBadge}
              <strong style="font-size:1rem;">${esc(r.jabatan)}</strong>
            </div>
            <div style="display:flex;align-items:center;gap:8px;">
              <strong style="color:var(--primary);">${fmtInt(r.total)} Kursi</strong>
              <button type="button" class="btn ${isPicked ? "btn-success" : "btn-secondary"} btn-sm" data-pick-row="${esc(
        r.instansi
      )}||${esc(r.jabatan)}">
                ${isPicked ? "Target Aktif ✓" : "Pilih Target"}
              </button>
            </div>
          </div>
          <div class="formasi-row-grid">
            <div><strong>Kualifikasi Pendidikan:</strong> ${esc(r.kualifikasi || "-")}</div>
            <div><strong>Unit Penempatan:</strong> ${esc(r.unit || "-")} ${r.eselon1 ? `(${esc(r.eselon1)})` : ""}</div>
            <div><strong>Wilayah / Lokasi:</strong> ${esc(r.wilayah || "-")}</div>
            <div class="pkg-specs" style="margin-top:4px;">
              <span class="spec-chip">Umum: ${fmtInt(r.umum)}</span>
              ${r.cumlaude ? `<span class="spec-chip">Cumlaude: ${fmtInt(r.cumlaude)}</span>` : ""}
              ${r.disabilitas ? `<span class="spec-chip">Disabilitas: ${fmtInt(r.disabilitas)}</span>` : ""}
              ${r.papua ? `<span class="spec-chip">Papua: ${fmtInt(r.papua)}</span>` : ""}
              ${r.kalimantan ? `<span class="spec-chip">Kalimantan: ${fmtInt(r.kalimantan)}</span>` : ""}
              ${r.gaji ? `<span class="spec-chip">Penghasilan: ${esc(r.gaji)}</span>` : ""}
            </div>
            <div class="muted small" style="margin-top:4px;">
              SK: ${esc(r.nomorSk || "-")} • Sumber: ${esc(r.sumber || "-")}
              ${r.catatan ? `<br/><em>Catatan: ${esc(r.catatan)}</em>` : ""}
            </div>
          </div>
        </article>
      `;
    })
    .join("");

  container.querySelectorAll("[data-pick-row]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const [inst, jab] = btn.dataset.pickRow.split("||");
      setTargetInstansi(inst, jab);
      container.querySelectorAll("[data-pick-row]").forEach((b) => {
        b.textContent = "Pilih Target";
        b.className = "btn btn-secondary btn-sm";
      });
      btn.textContent = "Target Aktif ✓";
      btn.className = "btn btn-success btn-sm";
      renderFormasiHeaderStats();
    });
  });
}

function renderPassingGrade() {
  const ov = formasiState.overview;
  if (!ov) return;
  const container = $("f-pg-table-wrap");
  container.innerHTML = `
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Kelompok</th>
            <th>Kategori / Instansi</th>
            <th>TWK Min</th>
            <th>TIU Min</th>
            <th>TKP Min</th>
            <th>Kumulatif / Cutoff 2024</th>
            <th>Target Aman 2026 (+10%)</th>
            <th>Keterangan</th>
          </tr>
        </thead>
        <tbody>
          ${ov.passingGrade
            .map(
              (r) => `
              <tr>
                <td><span class="muted small">${esc(r.bagian)}</span></td>
                <td><strong>${esc(r.kategori)}</strong></td>
                <td>${esc(r.twkMin)}</td>
                <td>${esc(r.tiuMin)}</td>
                <td>${esc(r.tkpMin)}</td>
                <td>${esc(r.kumulatifMin)}</td>
                <td><strong style="color:var(--accent);">${esc(r.targetAman)}</strong></td>
                <td class="small">${esc(r.keterangan)}</td>
              </tr>
            `
            )
            .join("")}
        </tbody>
      </table>
    </div>
  `;
}

async function loadAndRenderRekap() {
  const rq = formasiState.rekapQuery;
  const params = new URLSearchParams({
    q: rq.q,
    instansi: rq.instansi,
    page: String(rq.page),
    limit: String(rq.limit),
  });

  $("f-rekap-results").innerHTML = `<div class="loading-box">Memuat rekap 11.286 unit penempatan...</div>`;
  try {
    const res = await fetch(`./api/formasi/rekap?${params.toString()}`, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    $("f-rekap-summary").innerHTML = `Ditemukan <strong>${fmtInt(data.totalRows)}</strong> unit penempatan • Total <strong>${fmtInt(
      data.totalFormasi
    )}</strong> kursi (Hal ${data.page} / ${data.totalPages})`;
    $("f-rekap-prev").disabled = data.page <= 1;
    $("f-rekap-next").disabled = data.page >= data.totalPages;
    $("f-rekap-page-label").textContent = `Halaman ${data.page} / ${data.totalPages}`;

    $("f-rekap-results").innerHTML = data.rows
      .map(
        (r) => `
        <div class="formasi-row-card">
          <div class="formasi-row-top">
            <div>
              <span class="pill pill-info">${esc(r.instansi)}</span>
              <strong style="margin-left:6px;">${esc(r.unit)}</strong>
              <span class="muted small"> • ${esc(r.wilayah)}</span>
            </div>
            <strong>${fmtInt(r.total)} Formasi (${r.jumlahJabatan} jabatan)</strong>
          </div>
          <div class="muted small" style="margin-top:6px;">
            Eselon I/Kelompok: ${esc(r.eselon1)} | Umum ${fmtInt(r.umum)}, Cumlaude ${fmtInt(r.cumlaude)}, Disabilitas ${fmtInt(
          r.disabilitas
        )}, Papua ${fmtInt(r.papua)}
          </div>
          <div class="small" style="margin-top:4px;"><strong>Daftar Jabatan:</strong> ${esc(r.daftarJabatan)}</div>
        </div>
      `
      )
      .join("");
  } catch (err) {
    $("f-rekap-results").innerHTML = `<div class="card" style="color:var(--danger);">Gagal memuat rekap: ${esc(err.message)}</div>`;
  }
}

function renderExtras() {
  const ov = formasiState.overview;
  if (!ov) return;

  $("f-drive-list").innerHTML = `
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Folder</th>
            <th>Nama File</th>
            <th>Kategori</th>
            <th>Keterangan Isi</th>
            <th>Tautan</th>
          </tr>
        </thead>
        <tbody>
          ${ov.inventarisDrive
            .map(
              (f) => `
              <tr>
                <td class="small">${esc(f.folder)}</td>
                <td><strong>${esc(f.namaFile)}</strong> <span class="muted small">(${esc(f.tipe)})</span></td>
                <td><span class="pill pill-seed">${esc(f.kategori)}</span></td>
                <td class="small">${esc(f.keterangan)}</td>
                <td>${
                  f.driveId
                    ? `<a class="source-link-chip" href="https://drive.google.com/file/d/${esc(
                        f.driveId
                      )}/view" target="_blank" rel="noopener noreferrer">Buka Drive ↗</a>`
                    : "-"
                }</td>
              </tr>
            `
            )
            .join("")}
        </tbody>
      </table>
    </div>
  `;

  $("f-kemenkeu-ref-list").innerHTML = `
    <div class="table-scroll">
      <table class="data-table">
        <thead>
          <tr>
            <th>Eselon I</th>
            <th>Jabatan</th>
            <th>Jenjang &amp; Kualifikasi</th>
            <th>Total</th>
            <th>Sumber</th>
          </tr>
        </thead>
        <tbody>
          ${ov.kemenkeuRefEselonI
            .map(
              (k) => `
              <tr>
                <td><strong>${esc(k.eselon1)}</strong><div class="muted small">${esc(k.unitPenempatan)}</div></td>
                <td>${esc(k.jabatan)}</td>
                <td class="small"><strong>${esc(k.jenjang)}</strong> — ${esc(k.kualifikasi)}</td>
                <td><strong>${fmtInt(k.total)}</strong></td>
                <td class="small">${esc(k.sumberFile)}</td>
              </tr>
            `
            )
            .join("")}
        </tbody>
      </table>
    </div>
  `;
}

function bindFormasiEvents() {
  document.querySelectorAll("[data-fsubtab]").forEach((btn) => {
    btn.addEventListener("click", () => switchSubtab(btn.dataset.fsubtab));
  });

  $("f-ringkasan-search").addEventListener("input", (e) => {
    formasiState.ringkasanFilter = e.target.value;
    renderRingkasan();
  });

  let masterDebounce = null;
  const triggerMaster = (resetPage = true) => {
    if (resetPage) formasiState.masterQuery.page = 1;
    clearTimeout(masterDebounce);
    masterDebounce = setTimeout(() => loadAndRenderMaster(), 180);
  };

  $("f-master-q").addEventListener("input", (e) => {
    formasiState.masterQuery.q = e.target.value;
    triggerMaster(true);
  });
  $("f-master-smart").addEventListener("change", (e) => {
    formasiState.masterQuery.smart = e.target.checked;
    triggerMaster(true);
  });
  $("f-smart-presets")
    .querySelectorAll("[data-preset]")
    .forEach((chip) => {
      chip.addEventListener("click", () => {
        const val = chip.dataset.preset;
        $("f-master-q").value = val;
        $("f-master-smart").checked = true;
        $("f-master-sort").value = "relevance";
        formasiState.masterQuery.q = val;
        formasiState.masterQuery.smart = true;
        formasiState.masterQuery.sort = "relevance";
        formasiState.masterQuery.page = 1;
        loadAndRenderMaster();
      });
    });

  $("f-master-wilayah").addEventListener("input", (e) => {
    formasiState.masterQuery.wilayah = e.target.value;
    triggerMaster(true);
  });
  $("f-master-instansi").addEventListener("change", (e) => {
    formasiState.masterQuery.instansi = e.target.value;
    triggerMaster(true);
  });
  $("f-master-jenjang").addEventListener("change", (e) => {
    formasiState.masterQuery.jenjang = e.target.value;
    triggerMaster(true);
  });
  $("f-master-jalur").addEventListener("change", (e) => {
    formasiState.masterQuery.jalur = e.target.value;
    triggerMaster(true);
  });
  $("f-master-sort").addEventListener("change", (e) => {
    formasiState.masterQuery.sort = e.target.value;
    triggerMaster(true);
  });
  $("f-master-reset").addEventListener("click", () => {
    formasiState.masterQuery = {
      q: "",
      smart: true,
      instansi: "",
      jenjang: "",
      jalur: "",
      wilayah: "",
      sort: "relevance",
      page: 1,
      limit: 30,
    };
    $("f-master-q").value = "";
    $("f-master-smart").checked = true;
    $("f-master-wilayah").value = "";
    $("f-master-instansi").value = "";
    $("f-master-jenjang").value = "";
    $("f-master-jalur").value = "";
    $("f-master-sort").value = "relevance";
    loadAndRenderMaster();
  });

  $("f-master-prev").addEventListener("click", () => {
    if (formasiState.masterQuery.page > 1) {
      formasiState.masterQuery.page -= 1;
      loadAndRenderMaster();
    }
  });
  $("f-master-next").addEventListener("click", () => {
    formasiState.masterQuery.page += 1;
    loadAndRenderMaster();
  });

  let rekapDebounce = null;
  $("f-rekap-q").addEventListener("input", (e) => {
    formasiState.rekapQuery.q = e.target.value;
    formasiState.rekapQuery.page = 1;
    clearTimeout(rekapDebounce);
    rekapDebounce = setTimeout(() => loadAndRenderRekap(), 180);
  });
  $("f-rekap-instansi").addEventListener("change", (e) => {
    formasiState.rekapQuery.instansi = e.target.value;
    formasiState.rekapQuery.page = 1;
    loadAndRenderRekap();
  });
  $("f-rekap-prev").addEventListener("click", () => {
    if (formasiState.rekapQuery.page > 1) {
      formasiState.rekapQuery.page -= 1;
      loadAndRenderRekap();
    }
  });
  $("f-rekap-next").addEventListener("click", () => {
    formasiState.rekapQuery.page += 1;
    loadAndRenderRekap();
  });
}
