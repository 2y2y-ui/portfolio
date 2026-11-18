// 演出の進行（開始待ち → 演出中 → 完了）と、訪問者の操作の受け付け。

import { requestCommandOutputs } from "./api.js";
import { renderOutput } from "./output.js";
import { siteData } from "./site-data.js";
import { getCurrentLanguage, languages, setCurrentLanguage, getUiText } from "./i18n.js";
import { openingEntries, playOpening } from "./opening.js";
import { readStorage, writeStorage } from "./storage.js";

export const State = Object.freeze({
  Ready: "ready", // 開始待ち（背景タブで開かれた場合など）
  Playing: "playing", // 演出中
  Done: "done", // 演出が終わり、入力を受け付ける
});

const SEEN_KEY = "portfolio.openingSeen";
const MODIFIER_KEYS = new Set(["Shift", "Control", "Alt", "Meta"]);

// 表示履歴（displayHistory）は、入力と Python から受け取った両言語の出力として持つ。
// 言語を切り替えても、過去のコマンドを再送信せずに描き直せる。
//   { kind: "command", input: 入力そのまま, outputs: { ja: 出力, en: 出力 } }
//   { kind: "hint" }  … 演出後の案内文
//   { kind: "error", input: 入力そのまま }  … 通信失敗
function createCommandHistoryEntry(input, outputs) {
  return { kind: "command", input, outputs };
}
const HINT_ENTRY = Object.freeze({ kind: "hint" });

// 演出を省略して最終状態から始めるか
function shouldSkipOpening() {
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
  let displayHistory = []; // 画面に表示している内容。言語を切り替えたらここから描き直す
  let isSubmitting = false;
  // ↑↓ で呼び出す、訪問者が入力したコマンドの履歴（displayHistory とは別）
  const inputHistory = [];
  let inputHistoryIndex = 0;

  function setOpeningState(next) {
    state = next;
    terminal.setStateAttribute(next);
  }

  // ---- 描画 ----

  function updateUiLanguage() {
    terminal.updateUiLabels({
      lang: getCurrentLanguage(),
      skip: getUiText("skip"),
      skipHint: getUiText("skipHint"),
      inputLabel: getUiText("inputLabel"),
      langToggle: getUiText("langToggle"),
    });
    if (isSubmitting) terminal.setInputBusy(true, getUiText("loading"));
  }

  function appendHistoryEntry(entry) {
    switch (entry.kind) {
      case "command": {
        const rendered = renderOutput(entry.outputs[getCurrentLanguage()]);
        terminal.appendCommandAndOutput(entry.input, rendered);
        break;
      }
      case "hint":
        terminal.appendHintLine(getUiText("handoffHint"));
        break;
      case "error": {
        const rendered = renderOutput({
          lines: [[{ text: getUiText("requestFailed") }]],
          className: "error",
        });
        terminal.appendCommandAndOutput(entry.input, rendered);
        break;
      }
      default:
        throw new Error(`Unknown history entry: ${entry.kind}`);
    }
  }

  function redrawHistory() {
    terminal.clearLog();
    for (const entry of displayHistory) {
      appendHistoryEntry(entry);
    }
  }

  // ---- 進行 ----

  function startOpening() {
    if (state !== State.Ready) return;
    setOpeningState(State.Playing);
    abortController = new AbortController();
    terminal.setSkipControlsVisible(true);
    playOpening({
      terminal,
      config,
      signal: abortController.signal,
      onCommand: (entry) => displayHistory.push(createCommandHistoryEntry(entry.input, entry.outputs)),
    }).then((result) => {
      if (result !== "completed") return;
      finishOpeningAndEnableInput({ redraw: false });
      autoFocusInput();
    });
  }

  // 背景タブで開かれた場合は、タブが表示されてから始める
  function startOpeningWhenVisible() {
    if (document.visibilityState === "visible") {
      startOpening();
      return;
    }
    document.addEventListener("visibilitychange", function startOpeningOnVisibilityChange() {
      if (document.visibilityState !== "visible") return;
      document.removeEventListener("visibilitychange", startOpeningOnVisibilityChange);
      startOpening();
    });
  }

  // 演出を終えて、入力を受け付ける状態にする。何度呼んでもよい。
  //   redraw: true  … スキップ・2回目以降・動きを減らす設定。早送りではなく履歴データから描き直す
  //   redraw: false … 最後まで再生した場合。表示済みの行はそのままにして、案内だけを足す
  function finishOpeningAndEnableInput({ redraw }) {
    if (state === State.Done) return;
    setOpeningState(State.Done);
    abortController?.abort();

    if (redraw) {
      displayHistory = openingEntries.map((entry) => createCommandHistoryEntry(entry.input, entry.outputs));
      displayHistory.push(HINT_ENTRY);
      redrawHistory();
    } else {
      displayHistory.push(HINT_ENTRY);
      terminal.appendHintLine(getUiText("handoffHint"));
    }

    terminal.clearAndHideTypingLine();
    terminal.setSkipControlsVisible(false);
    terminal.enableInput();
    // 最後まで見た場合もスキップした場合も、見たことを記録する
    writeStorage(SEEN_KEY, "1");
  }

  // ---- フォーカス ----

  function autoFocusInput() {
    if (!coarsePointer) terminal.focusInput();
  }

  // スキップに使ったキーの文字が入力欄に入らないよう、キーを離してからフォーカスする。
  // その間に Tab などで別の要素へ移っていたら、フォーカスを奪わない
  function autoFocusInputAfterKeyUp() {
    document.addEventListener(
      "keyup",
      () => {
        const active = document.activeElement;
        if (!active || active === document.body || active === elements.skip) autoFocusInput();
      },
      { once: true },
    );
  }

  // ---- 操作 ----

  function changeDisplayLanguage(lang) {
    if (lang === getCurrentLanguage()) return;
    setCurrentLanguage(lang);
    updateUiLanguage();
    // 演出中ならスキップ扱いで最終状態にしてから、新しい言語で表示する
    if (state === State.Playing) {
      finishOpeningAndEnableInput({ redraw: true });
    } else if (state === State.Done) {
      redrawHistory();
    }
  }

  // 演出中のキー入力でスキップ。修飾キー単体は除く。
  // ブラウザ操作（Cmd+R など）を邪魔しないよう preventDefault はしない
  function skipOpeningOnKeydown(event) {
    if (state !== State.Playing || MODIFIER_KEYS.has(event.key)) return;
    finishOpeningAndEnableInput({ redraw: true });
    const withModifier = event.ctrlKey || event.metaKey || event.altKey;
    const onLangButton = event.target instanceof Element && event.target.closest("[data-lang-group]");
    if (!withModifier && !onLangButton) autoFocusInputAfterKeyUp();
  }

  function handleTerminalClick(event) {
    // 言語ボタンは changeDisplayLanguage 側で扱う
    if (event.target.closest("[data-lang-group]")) return;

    // 演出中のターミナル内クリック・タップ、スキップボタンでスキップ。
    // スマホでスキップのためにタップした場合はフォーカスしない（autoFocusInput が判定する）
    if (state === State.Playing) {
      finishOpeningAndEnableInput({ redraw: true });
      autoFocusInput();
      return;
    }

    // 出力の中のコマンド名をクリックしたら、そのコマンドを実行する
    const commandButton = event.target.closest("[data-command]");
    if (state === State.Done && commandButton) {
      // 実行後は入力欄へ戻す（スマホではキーボードが開かないよう autoFocusInput が判定する）
      runCommand(commandButton.dataset.command).then(autoFocusInput);
      return;
    }

    // 演出後はクリックで入力欄へ。リンクやボタンの操作、文字の選択中（コピー）は邪魔しない
    if (state !== State.Done || event.target.closest("a, button, input")) return;
    if (!window.getSelection().isCollapsed) return;
    terminal.focusInput();
  }

  // clear は画面と表示の履歴を消す。コマンド行も残さない
  function clearScreen() {
    displayHistory = [];
    redrawHistory();
  }

  async function runCommand(input) {
    if (state !== State.Done || isSubmitting) return;

    const hadInputFocus = document.activeElement === elements.input;
    rememberInput(input);
    isSubmitting = true;
    terminal.clearInput();
    terminal.setInputBusy(true, getUiText("loading"));

    let entry;
    try {
      const outputs = await requestCommandOutputs(input);
      entry = createCommandHistoryEntry(input, outputs);
    } catch (error) {
      console.error("Could not load command output", error);
      entry = { kind: "error", input };
    } finally {
      isSubmitting = false;
      terminal.setInputBusy(false);
    }

    if (entry.kind === "command" && entry.outputs[getCurrentLanguage()].clear) {
      clearScreen();
    } else {
      displayHistory.push(entry);
      appendHistoryEntry(entry);
    }
    // 待っている間に言語ボタンなどへ移った場合は、フォーカスを奪わない。
    if (hadInputFocus && document.activeElement === document.body) terminal.focusInput();
  }

  function rememberInput(input) {
    const trimmed = input.trim();
    if (trimmed !== "" && inputHistory.at(-1) !== trimmed) inputHistory.push(trimmed);
    inputHistoryIndex = inputHistory.length;
  }

  // ↑ で古い入力へ、↓ で新しい入力へ。一番新しい入力より先は空欄
  function recallInput(step) {
    if (inputHistory.length === 0) return;
    inputHistoryIndex = Math.min(Math.max(inputHistoryIndex + step, 0), inputHistory.length);
    terminal.setInput(inputHistory[inputHistoryIndex] ?? "");
  }

  // 入力の先頭が一致する候補を探し、共通する部分まで補う
  function completeInput() {
    const typed = terminal.readInput().trimStart();
    const matches = siteData.completions.filter((candidate) => candidate.startsWith(typed));
    if (matches.length === 0) return;

    let common = matches[0];
    for (const candidate of matches.slice(1)) {
      while (!candidate.startsWith(common)) common = common.slice(0, -1);
    }
    if (common.length > typed.length) terminal.setInput(common);
  }

  function handleInputKeydown(event) {
    // IME の変換中は、Enter・矢印キー・Tab を変換操作に任せる
    if (event.isComposing || event.keyCode === 229) return;

    switch (event.key) {
      case "Enter":
        event.preventDefault();
        runCommand(terminal.readInput());
        break;
      case "ArrowUp":
        event.preventDefault();
        recallInput(-1);
        break;
      case "ArrowDown":
        event.preventDefault();
        recallInput(1);
        break;
      case "Tab":
        // 空欄のときは、キーボードで次の要素へ移れるよう Tab を奪わない
        if (terminal.readInput().trim() === "" || event.shiftKey) return;
        event.preventDefault();
        completeInput();
        break;
      default:
        break;
    }
  }

  function initialize() {
    terminal.renderLanguageButtons(languages, changeDisplayLanguage);
    updateUiLanguage();

    document.addEventListener("keydown", skipOpeningOnKeydown);
    elements.window.addEventListener("click", handleTerminalClick);
    elements.input.addEventListener("keydown", handleInputKeydown);
    elements.input.addEventListener("input", terminal.updateInputEmptyAttribute);

    if (shouldSkipOpening()) {
      finishOpeningAndEnableInput({ redraw: true });
      autoFocusInput();
    } else {
      terminal.showEmptyTypingLine();
      startOpeningWhenVisible();
    }
  }

  return { initialize };
}
