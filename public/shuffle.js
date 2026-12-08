// Cryptographically seeded Mulberry32 + Fisher-Yates Auto-Flip Engine
export const LETTERS = ["A", "B", "C", "D", "E"];

export function generateFreshSeed(previousSeed = null) {
  const buf = new Uint32Array(1);
  let seed = 0;
  do {
    if (typeof crypto !== "undefined" && crypto.getRandomValues) {
      crypto.getRandomValues(buf);
      seed = buf[0] >>> 0;
    } else {
      seed = (Math.floor(Math.random() * 0xffffffff) ^ Date.now()) >>> 0;
    }
  } while (seed === 0 || seed === previousSeed);
  return seed;
}

export function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function fisherYates(items, rng) {
  const arr = items.slice();
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    const tmp = arr[i];
    arr[i] = arr[j];
    arr[j] = tmp;
  }
  return arr;
}

export function shuffleQuestionOptions(question, rng) {
  const origLetters = LETTERS.slice();
  const perm = fisherYates(origLetters, rng); // newPos index -> oldLetter
  const newOpsi = {};
  const oldToNew = {};

  LETTERS.forEach((newLetter, idx) => {
    const oldLetter = perm[idx];
    newOpsi[newLetter] = question.opsi[oldLetter];
    oldToNew[oldLetter] = newLetter;
  });

  const newKunci = oldToNew[question.kunci];
  let newSkor = null;
  if (question.skor) {
    newSkor = {};
    LETTERS.forEach((newLetter, idx) => {
      const oldLetter = perm[idx];
      newSkor[newLetter] = question.skor[oldLetter];
    });
  }

  return {
    ...question,
    origId: question.origId || question.id,
    origKunci: question.kunci,
    opsi: newOpsi,
    kunci: newKunci,
    skor: newSkor,
    optionMap: oldToNew,
  };
}

export function orderSignature(questions) {
  return questions
    .slice(0, 5)
    .map((q) => q.origId || q.id)
    .join("|");
}

export function buildFlippedRun(
  rawQuestions,
  {
    mode = "subtest",
    shuffleOptions = true,
    previousSeed = null,
    previousOrderSignature = null,
    fixedSeed = null,
  } = {}
) {
  let seed = fixedSeed || generateFreshSeed(previousSeed);
  let ordered = [];

  for (let attempt = 0; attempt < 8; attempt++) {
    const rng = mulberry32(seed);
    if (mode === "mixed") {
      ordered = fisherYates(rawQuestions, rng);
    } else {
      const twk = rawQuestions.filter((q) => q.subtest === "TWK");
      const tiu = rawQuestions.filter((q) => q.subtest === "TIU");
      const tkp = rawQuestions.filter((q) => q.subtest === "TKP");
      ordered = [
        ...fisherYates(twk, rng),
        ...fisherYates(tiu, rng),
        ...fisherYates(tkp, rng),
      ];
    }

    const sig = orderSignature(ordered);
    if (fixedSeed || !previousOrderSignature || sig !== previousOrderSignature) {
      break;
    }
    seed = generateFreshSeed(seed);
  }

  const optRng = mulberry32(seed ^ 0x9e3779b9);
  const questions = ordered.map((q, idx) => {
    const base = {
      ...q,
      origId: q.origId || q.id,
      displayNumber: idx + 1,
    };
    return shuffleOptions ? shuffleQuestionOptions(base, optRng) : base;
  });

  return {
    seed,
    seedHex: seed.toString(16).toUpperCase().padStart(8, "0"),
    orderSignature: orderSignature(questions),
    questions,
  };
}

export function sampleCrossPackageQuestions(allPackages, seed) {
  const rng = mulberry32(seed);
  const twkPool = [];
  const tiuVerbalPool = [];
  const tiuNumPool = [];
  const tiuFigPool = [];
  const tkpPool = [];

  for (const pkg of allPackages) {
    for (const q of pkg.questions) {
      if (q.subtest === "TWK") twkPool.push(q);
      else if (q.subtest === "TKP") tkpPool.push(q);
      else if (q.subtest === "TIU") {
        if (q.kategori.startsWith("Verbal")) tiuVerbalPool.push(q);
        else if (q.kategori.startsWith("Figural")) tiuFigPool.push(q);
        else tiuNumPool.push(q);
      }
    }
  }

  return [
    ...fisherYates(twkPool, rng).slice(0, 30),
    ...fisherYates(tiuVerbalPool, rng).slice(0, 10),
    ...fisherYates(tiuNumPool, rng).slice(0, 20),
    ...fisherYates(tiuFigPool, rng).slice(0, 5),
    ...fisherYates(tkpPool, rng).slice(0, 45),
  ];
}
