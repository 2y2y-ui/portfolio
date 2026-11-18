// 画面への描画。文字列はすべて textContent で入れ、HTML として解釈させない。

import { siteData } from "./site-data.js";

export function createElement(tag, { className, text } = {}) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

export function formatWindowTitle() {
  const { user, host, path } = siteData.terminal;
  return `${user}@${host}: ${path}`;
}

// 例: yuki@portfolio:~$（表示する値は content.py の TERMINAL）
function createPrompt() {
  const { user, host, path } = siteData.terminal;
  const prompt = createElement("span", { className: "prompt" });
  prompt.append(
    createElement("span", { className: "prompt-user", text: `${user}@${host}` }),
    ":",
    createElement("span", { className: "prompt-path", text: path }),
    "$ ",
  );
  return prompt;
}

// 確定したコマンド行。読み上げ用に、プロンプトとコマンドを1行のまとまりとして履歴に足す
function createCommandLine(input) {
  const line = createElement("div", { className: "line" });
  line.append(createPrompt(), input);
  return line;
}

function findTerminalElements(root) {
  const find = (name) => root.querySelector(`[data-${name}]`);
  return {
    window: find("window"),
    title: find("title"),
    langGroup: find("lang-group"),
    skip: find("skip"),
    skipHint: find("skip-hint"),
    screen: find("screen"),
    log: find("log"),
    live: find("live"),
    inputLine: find("input-line"),
    inputPrompt: find("input-prompt"),
    input: find("input"),
    requestStatus: find("request-status"),
  };
}

// 返す関数は this に依存しないので、単独でコールバックに渡してもよい
export function createTerminal(root = document) {
  const elements = findTerminalElements(root);

  const title = formatWindowTitle();
  elements.title.textContent = title;
  document.title = title;
  elements.inputPrompt.replaceChildren(createPrompt());

  // ---- 全体 ----

  function scrollToBottom() {
    elements.screen.scrollTop = elements.screen.scrollHeight;
  }

  // CSS とテストから参照できるよう、進行状態を属性に出す
  function setStateAttribute(state) {
    elements.window.dataset.state = state;
  }

  // スキップボタンと案内は演出中だけ出す
  function setSkipControlsVisible(isVisible) {
    elements.skip.hidden = !isVisible;
    elements.skipHint.hidden = !isVisible;
  }

  // ---- 入力中の行（演出用） ----

  // 1文字ずつ変わる部分なので、読み上げ対象外（aria-hidden は HTML 側で指定）
  function showEmptyTypingLine() {
    const typed = createElement("span", { className: "typed" });
    const cursor = createElement("span", { className: "cursor" });
    cursor.setAttribute("aria-hidden", "true");
    elements.live.replaceChildren(createPrompt(), typed, cursor);
    elements.live.classList.remove("is-typing");
    elements.live.hidden = false;
    scrollToBottom();
  }

  function appendTypedCharacter(char) {
    elements.live.querySelector(".typed").append(char);
  }

  function setTypingActive(isTyping) {
    elements.live.classList.toggle("is-typing", isTyping);
  }

  function clearAndHideTypingLine() {
    elements.live.hidden = true;
    elements.live.replaceChildren();
  }

  // Enter で確定：入力中の行を消し、確定済みの行として履歴に足す
  function commitTypedCommand(input) {
    clearAndHideTypingLine();
    elements.log.append(createCommandLine(input));
    scrollToBottom();
  }

  // ---- 履歴 ----

  // 出力の入れ物を履歴に足して返す。行は呼び出し側が入れる。rendered は renderOutput() の戻り値
  function appendOutputContainer(rendered) {
    const container = createElement("div", { className: "output" });
    if (rendered.className) container.classList.add(rendered.className);
    elements.log.append(container);
    return container;
  }

  // コマンド行と出力をまとめて足す（アニメーションなし）
  function appendCommandAndOutput(input, rendered) {
    elements.log.append(createCommandLine(input));
    if (rendered.lineElements.length > 0) {
      appendOutputContainer(rendered).append(...rendered.lineElements);
    }
    if (rendered.noteElement) elements.log.append(rendered.noteElement);
    scrollToBottom();
  }

  // 出力の後ろに付ける補足（演出で1行ずつ出す場合に使う）
  function appendOutputNote(rendered) {
    if (!rendered.noteElement) return;
    elements.log.append(rendered.noteElement);
    scrollToBottom();
  }

  // コマンドの出力ではない、案内の1行（演出後の案内文など）
  function appendHintLine(text) {
    elements.log.append(createElement("div", { className: "line note", text }));
    scrollToBottom();
  }

  function clearLog() {
    elements.log.replaceChildren();
  }

  // ---- 入力欄 ----

  // 最後のプロンプトの後ろの入力欄を使えるようにする
  function enableInput() {
    elements.input.disabled = false;
    elements.inputLine.hidden = false;
    scrollToBottom();
  }

  function focusInput() {
    elements.input.focus({ preventScroll: true });
    scrollToBottom();
  }

  function readInput() {
    return elements.input.value;
  }

  // 補完や履歴の呼び出しで入力欄を書き換え、カーソルを末尾に置く
  function setInput(value) {
    elements.input.value = value;
    elements.input.setSelectionRange(value.length, value.length);
    updateInputEmptyAttribute();
  }

  // 通信中の連続送信を防ぎ、待っている理由を表示する。
  function setInputBusy(isBusy, message = "") {
    elements.input.disabled = isBusy;
    elements.inputLine.setAttribute("aria-busy", String(isBusy));
    elements.requestStatus.hidden = !isBusy;
    elements.requestStatus.textContent = message;
    scrollToBottom();
  }

  // 空のときだけ、フォーカスがなければ入力位置にカーソルを出す（CSS の data-empty）
  function updateInputEmptyAttribute() {
    elements.inputLine.toggleAttribute("data-empty", elements.input.value === "");
  }

  function clearInput() {
    elements.input.value = "";
    updateInputEmptyAttribute();
  }

  // ---- 言語 ----

  function renderLanguageButtons(languages, onSelect) {
    const buttons = languages.map((lang) => {
      const button = createElement("button", {
        className: "lang-button",
        text: siteData.languages[lang],
      });
      button.type = "button";
      button.lang = lang;
      button.dataset.lang = lang;
      button.addEventListener("click", () => onSelect(lang));
      return button;
    });
    const separator = createElement("span", { className: "lang-separator", text: "|" });
    separator.setAttribute("aria-hidden", "true");
    elements.langGroup.replaceChildren(buttons[0], separator, ...buttons.slice(1));
  }

  // 言語によって変わる文言とラベルを反映する
  function updateUiLabels({ lang, skip, skipHint, inputLabel, langToggle }) {
    elements.skip.textContent = skip;
    elements.skipHint.textContent = skipHint;
    elements.input.setAttribute("aria-label", inputLabel);
    elements.langGroup.setAttribute("aria-label", langToggle);
    for (const button of elements.langGroup.querySelectorAll("button")) {
      button.setAttribute("aria-pressed", String(button.dataset.lang === lang));
    }
  }

  return {
    elements,
    scrollToBottom,
    setStateAttribute,
    setSkipControlsVisible,
    showEmptyTypingLine,
    appendTypedCharacter,
    setTypingActive,
    clearAndHideTypingLine,
    commitTypedCommand,
    appendOutputContainer,
    appendCommandAndOutput,
    appendOutputNote,
    appendHintLine,
    clearLog,
    enableInput,
    focusInput,
    readInput,
    setInput,
    setInputBusy,
    updateInputEmptyAttribute,
    clearInput,
    renderLanguageButtons,
    updateUiLabels,
  };
}
