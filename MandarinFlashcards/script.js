// Default vocabulary: Traditional Chinese, Pinyin and English.
const defaultWords = [
  { chinese: "努力", pinyin: "nǔ lì", meaning: "to work hard" },
  { chinese: "經驗", pinyin: "jīng yàn", meaning: "experience" },
  { chinese: "習慣", pinyin: "xí guàn", meaning: "habit; to get used to" },
  { chinese: "機會", pinyin: "jī huì", meaning: "opportunity" },
  { chinese: "勇氣", pinyin: "yǒng qì", meaning: "courage" },
  { chinese: "挑戰", pinyin: "tiǎo zhàn", meaning: "challenge" },
  { chinese: "乾脆", pinyin: "gān cuì", meaning: "simply; might as well" },
  { chinese: "堅持", pinyin: "jiān chí", meaning: "to persist" }
];

let words = defaultWords.slice();
try {
  const saved = JSON.parse(localStorage.getItem("mandarinWords"));
  if (Array.isArray(saved)) words = saved;
} catch (error) {
  // Keep using the default words if saved storage is unavailable.
}
let index = 0;
let flipped = false;

const card = document.getElementById("flashcard");
const message = document.getElementById("message");

function saveWords() {
  try {
    localStorage.setItem("mandarinWords", JSON.stringify(words));
    return true;
  } catch (error) {
    message.textContent = "Browser storage is unavailable. Changes will last only until you close this page.";
    return false;
  }
}

// Show the current Chinese word, or its answer after flipping.
function showCard() {
  const empty = words.length === 0;
  const item = words[index];
  document.getElementById("counter").textContent = empty ? "0 / 0" : (index + 1) + " / " + words.length;
  document.getElementById("progress-fill").style.width = empty ? "0%" : ((index + 1) / words.length * 100) + "%";
  document.getElementById("word").textContent = empty ? "No words yet" : item.chinese;
  document.getElementById("side").textContent = flipped ? "ANSWER" : "TRADITIONAL CHINESE";
  document.getElementById("pinyin").textContent = !empty && flipped ? item.pinyin : "";
  document.getElementById("meaning").textContent = !empty && flipped ? item.meaning : "";
  document.getElementById("hint").textContent = empty ? "Add a word below to start." : flipped ? "↻ Tap to hide answer" : "↻ Tap to reveal answer";
  card.classList.toggle("flipped", flipped);
  card.disabled = empty;
  document.getElementById("prev").disabled = empty;
  document.getElementById("next").disabled = empty;
  document.getElementById("random").disabled = words.length < 2;
}

function moveCard(step) {
  if (words.length === 0) return;
  index = (index + step + words.length) % words.length;
  flipped = false;
  showCard();
}

card.addEventListener("click", function () {
  flipped = !flipped;
  showCard();
});
document.getElementById("prev").addEventListener("click", function () { moveCard(-1); });
document.getElementById("next").addEventListener("click", function () { moveCard(1); });
document.getElementById("random").addEventListener("click", function () {
  if (words.length < 2) return;
  const step = 1 + Math.floor(Math.random() * (words.length - 1));
  moveCard(step);
});

// Build a list from the vocabulary array.
function showList() {
  const list = document.getElementById("word-list");
  list.replaceChildren();
  document.getElementById("word-count").textContent = words.length + " words";
  words.forEach(function (item, position) {
    const row = document.createElement("div");
    row.className = "word-row";
    const open = document.createElement("button");
    open.className = "word-text";
    const title = document.createElement("strong");
    title.textContent = item.chinese;
    const translation = document.createElement("span");
    translation.textContent = item.pinyin + " · " + item.meaning;
    open.append(title, translation);
    open.addEventListener("click", function () {
      index = position;
      flipped = false;
      showCard();
      card.scrollIntoView({ behavior: "smooth", block: "center" });
    });
    const remove = document.createElement("button");
    remove.className = "delete";
    remove.textContent = "×";
    remove.setAttribute("aria-label", "Delete " + item.chinese);
    remove.addEventListener("click", function () {
      if (!confirm("Delete " + item.chinese + "?")) return;
      words.splice(position, 1);
      if (position < index) index--;
      if (index >= words.length) index = Math.max(0, words.length - 1);
      flipped = false;
      message.textContent = "";
      saveWords();
      showCard();
      showList();
    });
    row.append(open, remove);
    list.append(row);
  });
}

// Read form inputs and add one word to the array.
document.getElementById("add-form").addEventListener("submit", function (event) {
  event.preventDefault();
  const chinese = document.getElementById("chinese-input").value.trim();
  const pinyin = document.getElementById("pinyin-input").value.trim();
  const meaning = document.getElementById("meaning-input").value.trim();
  if (!chinese || !pinyin || !meaning) {
    message.textContent = "Please fill in all three fields.";
    return;
  }
  words.push({ chinese: chinese, pinyin: pinyin, meaning: meaning });
  index = words.length - 1;
  flipped = false;
  if (saveWords()) message.textContent = "New word added!";
  event.target.reset();
  showCard();
  showList();
});

showCard();
showList();
