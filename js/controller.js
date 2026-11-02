// 演出の進行（開始待ち → 演出中 → 完了）と、訪問者の操作の受け付け。

import { runCommand } from "./commands.js";
import { getLang, languages, setLang, t } from "./i18n.js";
import { openingCommands, playOpening } from "./opening.js";
import { readStorage, writeStorage } from "./storage.js";

export const State = Object.freeze({
  Ready: "ready", // 開始待ち（背景タブで開かれた場合など）
  Playing: "playing", // 演出中
  Done: "done", // 演出が終わり、入力を受け付ける
});

const SEEN_KEY = "portfolio.openingSeen";
const MODIFIER_KEYS = new Set(["Shift", "Control", "Alt", "Meta"]);

// 画面の履歴は HTML ではなく「何を打ったか」のデータとして持つ（言語切り替えで描き直すため）
//   { kind: "command", input: 入力そのまま, command: 前後の空白を除いたもの }
//   { kind: "hint" }  … 演出後の案内文
function commandEntry(input) {
  return { kind: "command", input, command: input.trim() };
}
const HINT_ENTRY = Object.freeze({ kind: "hint" });

// 演出を省略して最終状態から始めるか
function shouldSkipIntro() {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const forceIntro = new URLSearchParams(window.location.search).get("intro") === "1";
  const seen = readStorage(SEEN_KEY) === "1";
  return reducedMotion || (seen && !forceIntro);
}

export function createController({ terminal, config }) {
  const { elements } = terminal;

  // スマホ・タブレットでは自動でフォーカスしない（キーボードが勝手に開いて画面が崩れるため）
  const coarsePointer = window.matchMedia("(pointer: coarse)").matches;

  let state = State.Ready;
  let abortController = null;
  let history = [];

  function setState(next) {
    state = next;
    terminal.setState(next);
  }

  // ---- 描画 ----

  function renderTexts() {
    terminal.setTexts({
      lang: getLang(),
      skip: t("skip"),
      skipHint: t("skipHint"),
      inputLabel: t("inputLabel"),
      langToggle: t("langToggle"),
    });
  }

  function renderHistory() {
    terminal.clearLog();
    for (const entry of history) {
      switch (entry.kind) {
        case "command":
          terminal.appendEntry(entry.input, runCommand(entry.command));
          break;
        case "hint":
          terminal.appendNote(t("handoffHint"));
          break;
        default:
          throw new Error(`Unknown history entry: ${entry.kind}`);
      }
    }
  }

  // ---- 進行 ----

  function playIntro() {
    if (state !== State.Ready) return;
    setState(State.Playing);
    abortController = new AbortController();
    terminal.setSkipVisible(true);
    playOpening({
      terminal,
      config,
      signal: abortController.signal,
      onCommand: (command) => history.push(commandEntry(command)),
    }).then((result) => {
      if (result !== "completed") return;
      finish({ redraw: false });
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

  // 演出を終えて、入力を受け付ける状態にする。何度呼んでもよい。
  //   redraw: true  … スキップ・2回目以降・動きを減らす設定。早送りではなく履歴データから描き直す
  //   redraw: false … 最後まで再生した場合。表示済みの行はそのままにして、案内だけを足す
  function finish({ redraw }) {
    if (state === State.Done) return;
    setState(State.Done);
    abortController?.abort();

    if (redraw) {
      history = [...openingCommands.map(commandEntry), HINT_ENTRY];
      renderHistory();
    } else {
      history.push(HINT_ENTRY);
      terminal.appendNote(t("handoffHint"));
    }

    terminal.hideLive();
    terminal.setSkipVisible(false);
    terminal.enableInput();
    // 最後まで見た場合もスキップした場合も、見たことを記録する
    writeStorage(SEEN_KEY, "1");
  }

  // ---- フォーカス ----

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

  // ---- 操作 ----

  function changeLang(lang) {
    if (lang === getLang()) return;
    setLang(lang);
    renderTexts();
    // 演出中ならスキップ扱いで最終状態にしてから、新しい言語で表示する
    if (state === State.Playing) {
      finish({ redraw: true });
    } else if (state === State.Done) {
      renderHistory();
    }
  }

  // 演出中のキー入力でスキップ。修飾キー単体は除く。
  // ブラウザ操作（Cmd+R など）を邪魔しないよう preventDefault はしない
  function handleKeydown(event) {
    if (state !== State.Playing || MODIFIER_KEYS.has(event.key)) return;
    finish({ redraw: true });
    const withModifier = event.ctrlKey || event.metaKey || event.altKey;
    const onLangButton = event.target instanceof Element && event.target.closest("[data-lang-group]");
    if (!withModifier && !onLangButton) autoFocusAfterKeyUp();
  }

  function handleWindowClick(event) {
    // 言語ボタンは changeLang 側で扱う
    if (event.target.closest("[data-lang-group]")) return;

    // 演出中のターミナル内クリック・タップ、スキップボタンでスキップ。
    // スマホでスキップのためにタップした場合はフォーカスしない（autoFocus が判定する）
    if (state === State.Playing) {
      finish({ redraw: true });
      autoFocus();
      return;
    }

    // 演出後はクリックで入力欄へ。リンクやボタンの操作、文字の選択中（コピー）は邪魔しない
    if (state !== State.Done || event.target.closest("a, button, input")) return;
    if (!window.getSelection().isCollapsed) return;
    terminal.focusInput();
  }

  function handleInputKeydown(event) {
    // IME の変換確定の Enter では送信しない
    if (event.key !== "Enter" || event.isComposing || event.keyCode === 229) return;
    event.preventDefault();
    const entry = commandEntry(terminal.readInput());
    history.push(entry);
    terminal.appendEntry(entry.input, runCommand(entry.command));
    terminal.clearInput();
  }

  function start() {
    terminal.renderLangButtons(languages, changeLang);
    renderTexts();

    document.addEventListener("keydown", handleKeydown);
    elements.window.addEventListener("click", handleWindowClick);
    elements.input.addEventListener("keydown", handleInputKeydown);
    elements.input.addEventListener("input", terminal.updateInputState);

    if (shouldSkipIntro()) {
      finish({ redraw: true });
      autoFocus();
    } else {
      terminal.startLive();
      playIntroWhenVisible();
    }
  }

  return { start };
}
