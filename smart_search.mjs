// Smart Search Rumpun Ilmu & Formasi Familiarity Matcher

export const RUMPUN_CLUSTERS = [
  {
    id: "it",
    label: "Teknologi Informasi & Ilmu Komputer",
    triggers: [
      "informatika", "teknik informatika", "ilmu komputer", "sistem informasi",
      "rekayasa perangkat lunak", "rpl", "teknik komputer", "teknologi informasi",
      "tkj", "cyber", "keamanan siber", "jaringan komputer", "teknologi rekayasa perangkat lunak",
      "komputer"
    ],
    relatedMajors: [
      "informatika", "teknik informatika", "sistem informasi", "ilmu komputer",
      "teknik komputer", "teknologi informasi", "rekayasa perangkat lunak",
      "sains data", "keamanan siber", "komputer"
    ],
    familiarJabatan: [
      "pranata komputer", "penata kelola sistem", "sandiman", "pengolah data",
      "manggala informatika", "analis sistem informasi", "statistisi"
    ],
  },
  {
    id: "stats_math",
    label: "Statistika, Matematika & Sains Data",
    triggers: ["statistika", "matematika", "sains data", "data science", "aktuaria"],
    relatedMajors: [
      "statistika", "matematika", "pendidikan matematika", "sains data",
      "sains data terapan", "aktuaria", "ilmu komputer"
    ],
    familiarJabatan: [
      "statistisi", "pranata komputer", "perencana", "analis kebijakan", "auditor"
    ],
  },
  {
    id: "ekonomi",
    label: "Ekonomi, Akuntansi, Manajemen & Keuangan",
    triggers: [
      "ekonomi", "akuntansi", "manajemen", "keuangan", "perbankan",
      "bisnis", "perpajakan", "pajak", "fiskal", "ekonomi pembangunan"
    ],
    relatedMajors: [
      "akuntansi", "manajemen", "ilmu ekonomi", "ekonomi pembangunan",
      "ekonomi", "keuangan", "perpajakan", "administrasi bisnis", "manajemen keuangan"
    ],
    familiarJabatan: [
      "auditor", "pemeriksa", "analis anggaran", "analis keuangan",
      "pengawas koperasi", "penelaah teknis kebijakan", "analis kebijakan",
      "statistisi", "perencana"
    ],
  },
  {
    id: "hukum",
    label: "Ilmu Hukum & Peradilan",
    triggers: [
      "hukum", "ilmu hukum", "tata negara", "pidana", "perdata",
      "syariah", "jinayah", "muamalah", "ahwal"
    ],
    relatedMajors: [
      "ilmu hukum", "hukum", "hukum tata negara", "hukum administrasi negara",
      "hukum pidana", "hukum ekonomi", "syariah"
    ],
    familiarJabatan: [
      "jaksa", "analis perkara peradilan", "calon hakim", "analis hukum",
      "analis keimigrasian", "analis hak asasi manusia", "perancang peraturan",
      "penelaah teknis kebijakan"
    ],
  },
  {
    id: "admpub",
    label: "Administrasi Publik, Pemerintahan & Sosial-Politik",
    triggers: [
      "administrasi publik", "administrasi negara", "ilmu pemerintahan",
      "kebijakan publik", "ilmu politik", "sosiologi", "antropologi",
      "kesejahteraan sosial", "hubungan internasional", "sosial"
    ],
    relatedMajors: [
      "administrasi publik", "administrasi negara", "ilmu pemerintahan",
      "kebijakan publik", "ilmu politik", "sosiologi", "ilmu sosial",
      "kesejahteraan sosial", "hubungan internasional"
    ],
    familiarJabatan: [
      "penelaah teknis kebijakan", "analis kebijakan", "analis sumber daya manusia",
      "perencana", "pengawas koperasi", "analis keimigrasian", "penyuluh sosial",
      "fasilitator pemerintahan"
    ],
  },
  {
    id: "agri_forest",
    label: "Pertanian, Kehutanan, Perikanan, Peternakan & Hayati",
    triggers: [
      "pertanian", "agribisnis", "agroteknologi", "agronomi", "kehutanan",
      "silvikultur", "peternakan", "perikanan", "kelautan", "akuakultur",
      "biologi", "konservasi", "ilmu tanah", "ekosistem"
    ],
    relatedMajors: [
      "pertanian", "ilmu pertanian", "agribisnis", "kehutanan", "pengelolaan hutan",
      "silvikultur", "peternakan", "perikanan", "ilmu kelautan", "akuakultur",
      "biologi", "biologi terapan", "konservasi sumber daya hutan", "sosial ekonomi pertanian"
    ],
    familiarJabatan: [
      "polisi kehutanan", "penyuluh kehutanan", "pengendali ekosistem hutan",
      "manggala agni", "penyuluh pertanian", "pengawas perikanan",
      "analis akuakultur", "statistisi"
    ],
  },
  {
    id: "kesehatan",
    label: "Kedokteran, Keperawatan, Farmasi, Gizi & Kesehatan",
    triggers: [
      "kedokteran", "dokter", "keperawatan", "perawat", "ners", "kebidanan",
      "bidan", "farmasi", "apoteker", "gizi", "dietetika", "kesehatan masyarakat",
      "kesmas", "radiologi", "radiodiagnostik", "fisioterapi", "sanitasi", "rekam medis"
    ],
    relatedMajors: [
      "profesi dokter", "profesi dokter gigi", "keperawatan", "ners",
      "kebidanan", "farmasi", "apoteker", "gizi", "dietetika",
      "kesehatan masyarakat", "radiologi", "radiodiagnostik"
    ],
    familiarJabatan: [
      "dokter", "perawat", "bidan", "apoteker", "radiografer",
      "nutrisionis", "administrator kesehatan", "sanitarian", "analis kebijakan"
    ],
  },
  {
    id: "telekom_elektro",
    label: "Teknik Telekomunikasi, Teknik Elektro, Elektronika & Jaringan",
    triggers: [
      "telekomunikasi", "teknik telekomunikasi", "rekayasa telekomunikasi",
      "jaringan telekomunikasi", "teknik elektro", "elektronika", "elektromedik"
    ],
    relatedMajors: [
      "telekomunikasi", "teknik telekomunikasi", "rekayasa telekomunikasi",
      "jaringan telekomunikasi", "telekomunikasi dan informatika",
      "teknik elektro", "elektronika", "teknik komputer dan jaringan"
    ],
    familiarJabatan: [
      "penata kelola sistem", "pranata komputer", "pranata hubungan masyarakat",
      "manggala informatika", "pengolah data dan informasi", "penelaah teknis kebijakan",
      "perencana", "operator laboratorium", "pranata laboratorium"
    ],
  },
  {
    id: "teknik",
    label: "Teknik Sipil, Industri, Mesin, Elektro, Arsitektur & Lingkungan",
    triggers: [
      "teknik sipil", "sipil", "teknik industri", "teknik mesin", "mesin",
      "teknik elektro", "elektro", "arsitektur", "perencanaan wilayah", "pwk",
      "planologi", "teknik lingkungan", "pertambangan", "geodesi", "geomatika",
      "geologi", "teknik kimia"
    ],
    relatedMajors: [
      "teknik sipil", "teknik industri", "teknik lingkungan", "teknik pertambangan",
      "perencanaan wilayah dan kota", "teknik elektro", "teknik mesin", "arsitektur",
      "teknik kimia", "geodesi"
    ],
    familiarJabatan: [
      "statistisi", "penata kelola", "pengendali dampak lingkungan",
      "pengawas", "penelaah teknis kebijakan", "perencana"
    ],
  },
  {
    id: "pendidikan",
    label: "Pendidikan, Keguruan & Akademik",
    triggers: ["pendidikan", "pgsd", "pgpaud", "tarbiyah", "keguruan", "pai", "pgmi"],
    relatedMajors: [
      "pendidikan", "pendidikan matematika", "ilmu pendidikan",
      "bimbingan dan konseling", "tarbiyah"
    ],
    familiarJabatan: [
      "dosen", "widyaiswara", "pengembang kurikulum",
      "pengembang teknologi pembelajaran", "statistisi"
    ],
  },
  {
    id: "komunikasi_bahasa",
    label: "Komunikasi, Bahasa, Sastra, Kearsipan & Desain",
    triggers: [
      "ilmu komunikasi", "komunikasi", "jurnalistik", "humas", "dkv",
      "desain komunikasi", "sastra", "bahasa inggris", "bahasa indonesia",
      "bahasa asing", "kearsipan", "perpustakaan"
    ],
    relatedMajors: [
      "ilmu komunikasi", "komunikasi", "sastra", "bahasa asing",
      "bahasa inggris", "desain komunikasi visual", "kearsipan", "ilmu perpustakaan"
    ],
    familiarJabatan: [
      "pranata hubungan masyarakat", "arsiparis", "pustakawan",
      "statistisi", "diplomat", "analis keimigrasian", "penelaah teknis kebijakan"
    ],
  },
  {
    id: "psikologi",
    label: "Psikologi & Konseling SDM",
    triggers: ["psikologi", "bimbingan konseling", "bimbingan dan konseling"],
    relatedMajors: ["psikologi", "psikologi islam", "bimbingan dan konseling"],
    familiarJabatan: [
      "analis sumber daya manusia", "psikolog klinis", "konselor",
      "penelaah teknis kebijakan"
    ],
  },
  {
    id: "slta",
    label: "Lulusan SLTA / SMA / SMK / Sederajat",
    triggers: ["sma", "smk", "slta", "sederajat", "madrasah aliyah", "paket c", "stm"],
    relatedMajors: ["slta", "sma", "smk", "sederajat", "smk kehutanan"],
    familiarJabatan: [
      "pemula", "penjaga tahanan", "pemeriksa keimigrasian",
      "polisi kehutanan pemula", "manggala agni pemula", "operator", "kelasi"
    ],
  },
];

const PREFIX_NOISE = new Set(["s-1", "s1", "d-iv", "d4", "d-iii", "d3", "s-2", "s2", "jurusan", "prodi", "program", "studi", "ilmu"]);

function escapeRegex(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

export function analyzeSmartQuery(rawInput) {
  const cleaned = String(rawInput || "").trim().toLowerCase();
  if (!cleaned) return null;

  const detected = [];
  for (const cluster of RUMPUN_CLUSTERS) {
    let matched = false;
    for (const trig of cluster.triggers) {
      const re = new RegExp(`(?:^|[^a-z0-9])${escapeRegex(trig)}(?:$|[^a-z0-9])`);
      if (re.test(cleaned)) {
        matched = true;
        break;
      }
    }
    if (matched) detected.push(cluster);
  }

  const rawTokens = cleaned.split(/[\s/,;|]+/).filter(Boolean);
  const coreTokens = rawTokens.filter((t) => !PREFIX_NOISE.has(t) && t.length >= 2);
  const directTokens = coreTokens.length > 0 ? coreTokens : rawTokens;

  const relatedMajors = new Set();
  const familiarJabatan = new Set();
  for (const c of detected) {
    c.relatedMajors.forEach((m) => relatedMajors.add(m));
    c.familiarJabatan.forEach((j) => familiarJabatan.add(j));
  }

  return {
    raw: cleaned,
    directTokens,
    detectedClusters: detected.map((c) => c.label),
    relatedMajors: Array.from(relatedMajors),
    familiarJabatan: Array.from(familiarJabatan),
  };
}

export function scoreMasterRowSmart(row, smartPlan) {
  if (!smartPlan) {
    return { score: 1, matchType: "all", matchLabel: "" };
  }

  const kual = row._kualLower;
  const jab = row._jabLower;
  const full = row._search;

  // 1. Direct / Exact check in Kualifikasi Pendidikan or Jabatan
  const allDirectInKual = smartPlan.directTokens.every((t) => kual.includes(t));
  const allDirectInJab = smartPlan.directTokens.every((t) => jab.includes(t));
  if (allDirectInKual || allDirectInJab) {
    return {
      score: 100 + (allDirectInKual ? 10 : 0),
      matchType: "exact",
      matchLabel: "Cocok Langsung",
    };
  }

  // 2. Related major in same Rumpun Ilmu
  let relatedHits = 0;
  for (const rm of smartPlan.relatedMajors) {
    if (kual.includes(rm)) relatedHits++;
  }
  if (relatedHits > 0) {
    return {
      score: 70 + Math.min(20, relatedHits * 4),
      matchType: "rumpun",
      matchLabel: "Rumpun Sejenis",
    };
  }

  // 3. Familiar cross-major Jabatan for this Rumpun Ilmu
  let jabHits = 0;
  for (const fj of smartPlan.familiarJabatan) {
    if (jab.includes(fj)) jabHits++;
  }
  if (jabHits > 0) {
    return {
      score: 45 + Math.min(15, jabHits * 5),
      matchType: "familiar",
      matchLabel: "Jabatan Familiar",
    };
  }

  // 4. Fallback: all tokens appear somewhere in unit/eselon/catatan
  if (smartPlan.directTokens.every((t) => full.includes(t))) {
    return {
      score: 25,
      matchType: "familiar",
      matchLabel: "Relevan Teks",
    };
  }

  return { score: 0, matchType: "none", matchLabel: "" };
}
