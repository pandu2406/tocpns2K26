const ROLE_TITLES = [
  "Full-Stack, GIS & Statistical Automation Specialist",
  "Cybersecurity & OWASP AppSec Enthusiast",
  "Pranata Komputer Ahli Pertama @ BPS RI",
  "Data Scientist & Small Area Estimation Practitioner",
];

const FALLBACK_REPOS = [
  { name: "tocpns2K26", description: "Tryout CAT SKD CPNS 2026 (100 Paket Auto-Flip) & Smart Search Formasi + Supabase", language: "HTML", homepage: "https://mpandud.vercel.app/tryoutcpns2026/", html_url: "https://github.com/pandu2406/tocpns2K26", stargazers_count: 1 },
  { name: "1504-sig", description: "GC-SBR Laravel & Leaflet.js Geospatial Business Register & Topology Audit", language: "HTML", homepage: "", html_url: "https://github.com/pandu2406/1504-sig", stargazers_count: 1 },
  { name: "bps1504-spaneng", description: "SPANENG — Sistem Penilaian dan Evaluasi Beban Kerja Mitra BPS (CodeIgniter 3)", language: "HTML", homepage: "", html_url: "https://github.com/pandu2406/bps1504-spaneng", stargazers_count: 1 },
  { name: "Mini-IPAS", description: "Susenas Dashboard — Interactive SPSS Data Analysis Platform (React + FastAPI)", language: "JavaScript", homepage: "", html_url: "https://github.com/pandu2406/Mini-IPAS", stargazers_count: 0 },
  { name: "ai-stock-analysis", description: "Quant & AI Stock Analysis with DistilBART NLP & LSTM Forecasting", language: "Python", homepage: "http://grizz-stockanalysis.streamlit.app/", html_url: "https://github.com/pandu2406/ai-stock-analysis", stargazers_count: 1 },
  { name: "pst-1504", description: "Real-Time Visitor Queue & WhatsApp Bot System for Pelayanan Statistik Terpadu", language: "TypeScript", homepage: "https://pst-1504.vercel.app", html_url: "https://github.com/pandu2406/pst-1504", stargazers_count: 1 },
  { name: "1504-BotFasih", description: "Bot otomatisasi approval pada website dan aplikasi mobile Fasih SM BPS", language: "Python", homepage: "", html_url: "https://github.com/pandu2406/1504-BotFasih", stargazers_count: 1 },
  { name: "1504-BotMatchapro", description: "Automation bot for BPS Matchapro field data matching workflow", language: "Python", homepage: "", html_url: "https://github.com/pandu2406/1504-BotMatchapro", stargazers_count: 1 },
  { name: "botprofilingSBR", description: "Bot Profiling SBR (Statistical Business Register) automation tool", language: "Python", homepage: "", html_url: "https://github.com/pandu2406/botprofilingSBR", stargazers_count: 1 },
  { name: "1504-simabarNG", description: "SIMABAR NG — Laravel-based asset & inventory management system", language: "Blade", homepage: "", html_url: "https://github.com/pandu2406/1504-simabarNG", stargazers_count: 0 },
  { name: "bps1504-LP_ChatbotWA", description: "Landing page & WhatsApp Chatbot integration for BPS Batang Hari", language: "PHP", homepage: "", html_url: "https://github.com/pandu2406/bps1504-LP_ChatbotWA", stargazers_count: 1 },
  { name: "1504-portalcerdas", description: "Portal Cerdas BPS 1504 internal web hub", language: "HTML", homepage: "", html_url: "https://github.com/pandu2406/1504-portalcerdas", stargazers_count: 1 },
  { name: "1504-sidia", description: "SIDIA — Digital archive & administrative portal", language: "Other", homepage: "", html_url: "https://github.com/pandu2406/1504-sidia", stargazers_count: 0 },
  { name: "bps1504-simabar", description: "SIMABAR — Sistem manajemen barang internal BPS 1504", language: "JavaScript", homepage: "", html_url: "https://github.com/pandu2406/bps1504-simabar", stargazers_count: 1 },
  { name: "bps1504-temfora", description: "TEMFORA — Portal internal BPS 1504", language: "JavaScript", homepage: "", html_url: "https://github.com/pandu2406/bps1504-temfora", stargazers_count: 1 },
  { name: "Python_Project", description: "Jupyter Notebook & Python Data Science exploration scripts", language: "Jupyter Notebook", homepage: "", html_url: "https://github.com/pandu2406/Python_Project", stargazers_count: 1 },
];

const LANG_COLORS = {
  Python: "#3572A5",
  JavaScript: "#f1e05a",
  TypeScript: "#3178c6",
  PHP: "#4F5D95",
  HTML: "#e34c26",
  CSS: "#563d7c",
  Blade: "#f7523f",
  Java: "#b07219",
  "Jupyter Notebook": "#DA5B0B",
};

const THEME_KEY = "mp_portfolio_theme";

function showToast(msg) {
  const el = document.getElementById("toast");
  if (!el) return;
  el.textContent = msg;
  el.classList.add("is-visible");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => el.classList.remove("is-visible"), 2600);
}

function initTheme() {
  const saved = localStorage.getItem(THEME_KEY);
  const initial = saved === "light" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", initial);
  const icon = document.getElementById("theme-icon");
  if (icon) icon.textContent = initial === "light" ? "🌙" : "☀️";

  document.getElementById("theme-toggle")?.addEventListener("click", () => {
    const current = document.documentElement.getAttribute("data-theme");
    const next = current === "light" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem(THEME_KEY, next);
    if (icon) icon.textContent = next === "light" ? "🌙" : "☀️";
  });
}

function initMobileNav() {
  const toggle = document.getElementById("menu-toggle");
  const links = document.getElementById("nav-links");
  if (!toggle || !links) return;

  toggle.addEventListener("click", () => {
    const isOpen = links.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  links.querySelectorAll("a").forEach((a) => {
    a.addEventListener("click", () => {
      links.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

function initAvatarFallback() {
  const wrap = document.getElementById("avatar-wrap");
  const img = wrap?.querySelector("img");
  if (!wrap || !img) return;
  img.addEventListener("error", () => wrap.classList.add("is-fallback"));
}

function initRoleRotator() {
  const el = document.getElementById("role-rotator-text");
  if (!el) return;
  let idx = 0;
  setInterval(() => {
    idx = (idx + 1) % ROLE_TITLES.length;
    el.textContent = ROLE_TITLES[idx];
  }, 3400);
}

function initProjectFilter() {
  const buttons = document.querySelectorAll("#projects .filter-btn");
  const cards = document.querySelectorAll("#projects-grid .project-card");
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.filter || "all";
      buttons.forEach((b) => b.classList.toggle("active", b === btn));
      cards.forEach((card) => {
        const cats = (card.dataset.cat || "").split(/\s+/);
        const match = target === "all" || cats.includes(target);
        card.classList.toggle("is-hidden", !match);
      });
    });
  });
}

function initCopyButtons() {
  document.querySelectorAll("[data-copy-email]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const email = btn.dataset.copyEmail;
      if (!email) return;
      try {
        await navigator.clipboard.writeText(email);
        showToast(`Email disalin: ${email}`);
      } catch {
        window.location.href = `mailto:${email}`;
      }
    });
  });
}

function initRevealAnimations() {
  const els = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) return;
  els.forEach((el) => {
    const rect = el.getBoundingClientRect();
    if (rect.top > window.innerHeight * 0.96) {
      el.classList.add("is-pending");
    }
  });
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.remove("is-pending");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08 }
  );
  els.forEach((el) => io.observe(el));
}

function normalizeUrl(raw) {
  if (!raw || typeof raw !== "string") return "";
  const trimmed = raw.trim();
  if (!trimmed) return "";
  return /^https?:\/\//i.test(trimmed) ? trimmed : `https://${trimmed}`;
}

function createRepoCard(repo) {
  const card = document.createElement("article");
  card.className = "repo-card";

  const top = document.createElement("div");
  const title = document.createElement("h4");
  const link = document.createElement("a");
  link.href = repo.html_url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  link.textContent = repo.name;
  title.appendChild(link);

  const desc = document.createElement("p");
  desc.textContent =
    repo.description ||
    "Repositori proyek perangkat lunak / otomasi di GitHub @pandu2406.";
  top.append(title, desc);

  const meta = document.createElement("div");
  meta.className = "repo-meta";

  const langSpan = document.createElement("span");
  const lang = repo.language || "Other";
  const dot = document.createElement("span");
  dot.className = "lang-dot";
  dot.style.background = LANG_COLORS[lang] || "#94a3b8";
  langSpan.append(dot, document.createTextNode(lang));

  const right = document.createElement("div");
  right.style.display = "flex";
  right.style.gap = "0.6rem";
  right.style.alignItems = "center";

  const liveUrl = normalizeUrl(repo.homepage);
  if (liveUrl) {
    const demo = document.createElement("a");
    demo.className = "text-link is-emerald";
    demo.href = liveUrl;
    demo.target = "_blank";
    demo.rel = "noopener noreferrer";
    demo.textContent = "Demo ↗";
    right.appendChild(demo);
  }

  const stars = document.createElement("span");
  stars.textContent = `★ ${repo.stargazers_count ?? 0}`;
  right.appendChild(stars);

  meta.append(langSpan, right);
  card.append(top, meta);
  return card;
}

async function initGitHubRepos() {
  const grid = document.getElementById("repo-grid");
  const filtersEl = document.getElementById("repo-lang-filters");
  const searchEl = document.getElementById("repo-search");
  const statusEl = document.getElementById("repo-sync-status");
  if (!grid || !filtersEl || !searchEl || !statusEl) return;

  let repos = FALLBACK_REPOS;
  let sourceLabel = "Snapshot Tersimpan (25 Public Repos)";

  try {
    const resp = await fetch(
      "https://api.github.com/users/pandu2406/repos?per_page=100&sort=updated",
      { headers: { Accept: "application/vnd.github+json" } }
    );
    if (resp.ok) {
      const data = await resp.json();
      if (Array.isArray(data) && data.length > 0) {
        const descFallbackMap = new Map(
          FALLBACK_REPOS.map((r) => [r.name, r.description])
        );
        repos = data
          .filter((r) => !r.fork)
          .map((r) => ({
            ...r,
            description: r.description || descFallbackMap.get(r.name) || "",
            language: r.language || "Other",
          }));
        sourceLabel = `Live GitHub API · ${repos.length} Repos`;
      }
    }
  } catch {
    // Silent fallback when offline or rate-limited
  }

  statusEl.textContent = sourceLabel;

  const counts = new Map();
  repos.forEach((r) => {
    const lang = r.language || "Other";
    counts.set(lang, (counts.get(lang) || 0) + 1);
  });

  const topLangs = Array.from(counts.entries())
    .sort((a, b) => b[1] - a[1])
    .slice(0, 6)
    .map(([lang]) => lang);

  let activeLang = "All";

  function renderRepos() {
    const q = searchEl.value.trim().toLowerCase();
    const filtered = repos.filter((r) => {
      const langOk = activeLang === "All" || (r.language || "Other") === activeLang;
      if (!langOk) return false;
      if (!q) return true;
      const hay = `${r.name} ${r.description || ""} ${r.language || ""}`.toLowerCase();
      return hay.includes(q);
    });

    grid.innerHTML = "";
    if (filtered.length === 0) {
      const empty = document.createElement("p");
      empty.style.color = "var(--text-muted)";
      empty.textContent = "Tidak ada repositori yang cocok dengan pencarian Anda.";
      grid.appendChild(empty);
      return;
    }
    filtered.slice(0, 12).forEach((r) => grid.appendChild(createRepoCard(r)));
  }

  ["All", ...topLangs].forEach((lang) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `filter-btn${lang === "All" ? " active" : ""}`;
    btn.textContent = lang === "All" ? `All (${repos.length})` : lang;
    btn.addEventListener("click", () => {
      activeLang = lang;
      filtersEl.querySelectorAll(".filter-btn").forEach((b) =>
        b.classList.toggle("active", b === btn)
      );
      renderRepos();
    });
    filtersEl.appendChild(btn);
  });

  searchEl.addEventListener("input", renderRepos);
  renderRepos();
}

function initThesisTabs() {
  const buttons = document.querySelectorAll("[data-thesis-tab]");
  const panels = document.querySelectorAll("[data-thesis-panel]");
  if (buttons.length === 0 || panels.length === 0) return;

  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.thesisTab;
      buttons.forEach((b) => b.classList.toggle("active", b === btn));
      panels.forEach((p) => p.classList.toggle("active", p.dataset.thesisPanel === target));
    });
  });
}

initTheme();
initMobileNav();
initAvatarFallback();
initRoleRotator();
initProjectFilter();
initThesisTabs();
initCopyButtons();
initRevealAnimations();
initGitHubRepos();
