// 初期化。各モジュールを組み立てるだけで、表示内容や描画の詳細は持たない。

import { runCommand } from "./commands.js";
import { config } from "./config.js";
import { applyLang, getLang, languages, setLang, t } from "./i18n.js";
import { estimateMaxDurationMs, openingCommands, playOpening } from "./opening.js";
import { readStorage, writeStorage } from "./storage.js";
import { createTerminal } from "./terminal.js";

const SEEN_KEY = "portfolio.openingSeen";
const MODIFIER_KEYS = new Set(["Shift", "Control", "Alt", "Meta"]);

const terminal = createTerminal();
const { elements } = terminal;

// スマホ・タブレットでは自動でフォーカスしない（キーボードが勝手に開いて画面が崩れるため）
const coarsePointer = window.matchMedia("(pointer: coarse)").matches;

// "ready"（開始待ち）→ "playing"（演出中）→ "done"（最終状態）
let state = "ready";
let controller = null;

// 画面の履歴は HTML ではなく「何を打ったか」のデータとして持つ（言語切り替えで描き直すため）
// 例: [{ input: "whoami", command: "whoami" }, { kind: "hint" }]
let history = [];

function renderTexts() {
  terminal.setTexts({
    lang: getLang(),
    skip: t("skip"),
    skipHint: t("skipHint"),
    inputLabel: t("inputLabel"),
    langToggle: t("langToggle"),
  });
}

function renderLog() {
  terminal.clearLog();
  for (const entry of history) {
    if (entry.kind === "hint") {
      terminal.appendNote(t("handoffHint"));
    } else {
      terminal.appendEntry(entry.input, runCommand(entry.command));
    }
  }
}

// 最終状態に共通する後始末。最後まで見た場合もスキップした場合も、見たことを記録する
function enterDone() {
  state = "done";
  controller?.abort();
  terminal.hideLive();
  terminal.setSkipVisible(false);
  elements.window.dataset.state = "done";
  terminal.enableInput();
  writeStorage(SEEN_KEY, "1");
}

function autoFocus() {
  if (!coarsePointer) terminal.focusInput();
}

// スキップに使ったキーの文字が入力欄に入らないよう、キーを離してからフォーカスする。
// その間に Tab などで別の要素へ移っていたら、フォーカスを奪わない
function autoFocusAfterKeyUp() {
  document.addEventListener(
    "keyup",
    () => {
      const active = document.activeElement;
      if (!active || active === document.body || active === elements.skip) autoFocus();
    },
    { once: true },
  );
}

function submitInput() {
  const input = elements.input.value;
  const entry = { input, command: input.trim() };
  history.push(entry);
  terminal.appendEntry(entry.input, runCommand(entry.command));
  terminal.clearInput();
}

// スキップ・2回目以降・動きを減らす設定で使う。早送りではなく、データから描き直す
function renderFinal() {
  if (state === "done") return;
  history = [...openingCommands.map((command) => ({ input: command, command })), { kind: "hint" }];
  renderLog();
  enterDone();
}

// 最後まで再生した場合。表示済みの行はそのままにして、案内だけを足す
function completeOpening() {
  if (state === "done") return;
  history.push({ kind: "hint" });
  terminal.appendNote(t("handoffHint"));
  enterDone();
}

function playIntro() {
  if (state !== "ready") return;
  state = "playing";
  elements.window.dataset.state = "playing";
  controller = new AbortController();
  terminal.setSkipVisible(true);
  playOpening({
    terminal,
    config,
    signal: controller.signal,
    onCommand: (command) => history.push({ input: command, command }),
  }).then((result) => {
    if (result !== "completed") return;
    completeOpening();
    autoFocus();
  });
}

// 背景タブで開かれた場合は、タブが表示されてから始める
function playIntroWhenVisible() {
  if (document.visibilityState === "visible") {
    playIntro();
    return;
  }
  document.addEventListener("visibilitychange", function onVisible() {
    if (document.visibilityState !== "visible") return;
    document.removeEventListener("visibilitychange", onVisible);
    playIntro();
  });
}

function changeLang(lang) {
  if (lang === getLang()) return;
  setLang(lang);
  renderTexts();
  // 演出中ならスキップ扱いで最終状態にしてから、新しい言語で表示する
  if (state === "playing") {
    renderFinal();
  } else if (state === "done") {
    renderLog();
  }
}

// 演出中のキー入力でスキップ。修飾キー単体は除く。
// ブラウザ操作（Cmd+R など）を邪魔しないよう preventDefault はしない
document.addEventListener("keydown", (event) => {
  if (state !== "playing" || MODIFIER_KEYS.has(event.key)) return;
  renderFinal();
  const withModifier = event.ctrlKey || event.metaKey || event.altKey;
  const onLangButton = event.target instanceof Element && event.target.closest("[data-lang-group]");
  if (!withModifier && !onLangButton) autoFocusAfterKeyUp();
});

elements.window.addEventListener("click", (event) => {
  // 言語ボタンは changeLang 側で扱う
  if (event.target.closest("[data-lang-group]")) return;

  // 演出中のターミナル内クリック・タップ、スキップボタンでスキップ。
  // スマホでスキップのためにタップした場合はフォーカスしない（autoFocus が判定する）
  if (state === "playing") {
    renderFinal();
    autoFocus();
    return;
  }

  // 演出後はクリックで入力欄へ。リンクやボタンの操作、文字の選択中（コピー）は邪魔しない
  if (state !== "done" || event.target.closest("a, button, input")) return;
  if (!window.getSelection().isCollapsed) return;
  terminal.focusInput();
});

elements.input.addEventListener("keydown", (event) => {
  // IME の変換確定の Enter では送信しない
  if (event.key !== "Enter" || event.isComposing || event.keyCode === 229) return;
  event.preventDefault();
  submitInput();
});

elements.input.addEventListener("input", () => terminal.updateInputState());

applyLang();
terminal.renderLangButtons(languages, changeLang);
renderTexts();

const estimatedMs = estimateMaxDurationMs(config);
if (estimatedMs > config.maxTotalMs) {
  console.warn(`Opening may take ${estimatedMs}ms (limit: ${config.maxTotalMs}ms)`);
}

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const forceIntro = new URLSearchParams(window.location.search).get("intro") === "1";
const seen = readStorage(SEEN_KEY) === "1";

if (reducedMotion || (seen && !forceIntro)) {
  renderFinal();
  autoFocus();
} else {
  terminal.startLive();
  playIntroWhenVisible();
}
