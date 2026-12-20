const query = document.querySelector("#query");
const clear = document.querySelector("#clear");
const filters = document.querySelector("#filters");
const results = document.querySelector("#results");
const title = document.querySelector("#result-title");
const count = document.querySelector("#result-count");
const partial = document.querySelector("#partial");
const empty = document.querySelector("#empty");
const suggestions = document.querySelector("#suggestions");
const more = document.querySelector("#more");
const template = document.querySelector("#work-card");
const copyStatus = document.querySelector("#copy-status");
const pageSize = 12;
const particles = /^[のをでにへとや]$/u;
const segmenter = typeof Intl.Segmenter === "function"
  ? new Intl.Segmenter("ja", { granularity: "word" })
  : null;
const normalize = (value) => value.normalize("NFKC").toLowerCase();
const jobs = [...numberedJobs, ...workExamples].map((fields) => ({
  fields,
  searchText: normalize(fields[1] + " " + fields[4] + " " + fields[2]),
  popularity: fields[6],
}));
const categories = ["すべて", ...new Set(numberedJobs.map(([category]) => category)), "依頼例"];
const popular = jobs.filter(({ popularity }) => popularity).sort((a, b) => a.popularity - b.popularity);
let selected = "すべて";
let showCatalog = false;
let filtered = [];
let shown = 0;

for (const category of categories) {
  const button = document.createElement("button");
  button.type = "button";
  button.value = category;
  button.textContent = category === "すべて" ? "すべての仕事" : category + " " + findJobs([], category).length;
  button.addEventListener("click", () => {
    selected = category;
    showCatalog = true;
    filterJobs();
  });
  filters.append(button);
}

function createCard([category, jobTitle, prompt, output, , guide, , prepare, id]) {
  const card = template.content.firstElementChild.cloneNode(true);
  card.querySelector(".job-category").textContent = id ? id + "　" + category : "依頼例　" + category;
  card.querySelector(".prepare").textContent = prepare;
  if (id) card.querySelector(".check-label").textContent = "仕上げの点検";
  card.querySelector("h3").textContent = jobTitle;
  const promptText = card.querySelector(".prompt");
  promptText.textContent = prompt;
  card.querySelector(".output").textContent = output;
  card.querySelector(".guide").textContent = guide;
  const button = card.querySelector(".copy");
  let copyTimer;
  button.addEventListener("click", async () => {
    clearTimeout(copyTimer);
    copyStatus.textContent = "";
    try {
      await navigator.clipboard.writeText(prompt);
      copyStatus.textContent = "頼み方をコピーしました。";
      button.textContent = "コピーしました";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(promptText);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copyStatus.textContent = "頼み方を選択しました。ブラウザのコピー操作を使ってください。";
      button.textContent = "選択した文をコピー";
    }
    copyTimer = setTimeout(() => { button.textContent = "頼み方をコピー"; }, 2000);
  });
  return card;
}

function showNext(moveFocus = false) {
  const next = filtered.slice(shown, shown + pageSize).map(({ fields }) => createCard(fields));
  results.append(...next);
  shown += next.length;
  count.textContent = shown < filtered.length
    ? `${filtered.length}件中 ${shown}件を表示`
    : `${filtered.length}件`;
  more.hidden = shown >= filtered.length;
  if (moveFocus && next.length) {
    const firstHeading = next[0].querySelector("h3");
    firstHeading.tabIndex = -1;
    firstHeading.focus();
  }
}

function splitWords(value) {
  return value.trim().split(/\s+/).filter(Boolean);
}

function searchWords(value) {
  const phrase = value.trim()
    .replace(/[。！？!?]+$/u, "")
    .replace(/(?:を|が|で)?\s*(?:作り|つくり|送り|探し|調べ|知り|見|頼み|確認し|し)たい(?:です)?$/u, "")
    .replace(/(?:について|のこと)$/u, "")
    .replace(/[、,]/g, " ");
  const separated = segmenter
    ? Array.from(segmenter.segment(phrase), ({ segment }) => particles.test(segment) ? " " : segment).join("")
    : phrase.replace(/[のをでにへとや]/gu, " ");
  return [...new Set(splitWords(separated))];
}

function findJobs(words, category) {
  return jobs.filter(({ fields, searchText }) =>
    (category === "すべて" || (category === "依頼例" ? !fields[8] : fields[0] === category))
    && words.every((word) => searchText.includes(word))
  );
}

function rankedMatches(words, category) {
  return findJobs([], category)
    .map((job) => ({
      job,
      matches: words.filter((word) => job.searchText.includes(word)).length,
    }))
    .filter(({ matches }) => matches > 0)
    .sort((a, b) => b.matches - a.matches)
    .map(({ job }) => job);
}

function showSuggestions(words) {
  const available = selected === "すべて"
    ? popular.slice(0, 3)
    : findJobs([], selected).slice(0, 3);
  const related = rankedMatches(words, "すべて");
  const suggested = [...new Set([...related, ...available])].slice(0, 3);
  suggestions.replaceChildren(...suggested.map(({ fields }) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "button secondary";
    button.textContent = fields[1];
    button.addEventListener("click", () => {
      selected = "すべて";
      query.value = fields[1];
      filterJobs();
      title.tabIndex = -1;
      title.focus();
    });
    return button;
  }));
}

function filterJobs() {
  const value = normalize(query.value);
  const words = splitWords(value);
  const rewritten = searchWords(value);
  const featured = selected === "すべて" && words.length === 0 && !showCatalog;
  title.textContent = featured ? "よくある仕事" : "頼み方の例";
  filtered = featured ? popular : findJobs(words, selected);
  // 検索した依頼文と同じ例があれば、部分一致より先に出す。
  if (words.length) {
    const exact = ({ fields }) => [fields[1], fields[2], fields[8]].some(
      (term) => term && normalize(term) === value.trim()
    );
    filtered.sort((a, b) => Number(exact(b)) - Number(exact(a)));
  }
  if (!filtered.length && rewritten.length) {
    filtered = findJobs(rewritten, selected);
  }
  partial.hidden = true;
  if (!filtered.length && rewritten.length) {
    filtered = rankedMatches(rewritten, selected);
    partial.hidden = filtered.length === 0;
  }
  shown = 0;
  results.replaceChildren();
  empty.hidden = filtered.length !== 0;
  if (!empty.hidden) showSuggestions(rewritten);
  for (const button of filters.children) {
    button.setAttribute("aria-pressed", String(!featured && button.value === selected));
  }
  showNext();
}

query.addEventListener("input", filterJobs);
clear.addEventListener("click", () => {
  query.value = "";
  showCatalog = false;
  selected = "すべて";
  query.focus();
  filterJobs();
});
more.addEventListener("click", () => showNext(true));
filterJobs();
