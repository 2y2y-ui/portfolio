// 画面への描画。文字列はすべて textContent で入れ、HTML として解釈させない。

import { content } from "./content.js";

export function createElement(tag, { className, text } = {}) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

export function windowTitle() {
  const { user, host, path } = content.terminal;
  return `${user}@${host}: ${path}`;
}

// guest@portfolio:~$
function createPrompt() {
  const { user, host, path } = content.terminal;
  const prompt = createElement("span", { className: "prompt" });
  prompt.append(
    createElement("span", { className: "prompt-user", text: `${user}@${host}` }),
    ":",
    createElement("span", { className: "prompt-path", text: path }),
    "$ ",
  );
  return prompt;
}

export function createTerminal(root = document) {
  const find = (name) => root.querySelector(`[data-${name}]`);
  const elements = {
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
  };

  const title = windowTitle();
  elements.title.textContent = title;
  document.title = title;
  elements.inputPrompt.replaceChildren(createPrompt());

  // 確定したコマンド行。読み上げ用に、プロンプトとコマンドを1行のまとまりとして履歴に足す
  function createCommandLine(input) {
    const line = createElement("div", { className: "line" });
    line.append(createPrompt(), input);
    return line;
  }

  return {
    elements,

    scrollToBottom() {
      elements.screen.scrollTop = elements.screen.scrollHeight;
    },

    // 入力中の行を出す。1文字ずつ変わる部分なので aria-hidden（HTML 側で指定）
    startLive() {
      const typed = createElement("span", { className: "typed" });
      const cursor = createElement("span", { className: "cursor" });
      cursor.setAttribute("aria-hidden", "true");
      elements.live.replaceChildren(createPrompt(), typed, cursor);
      elements.live.classList.remove("is-typing");
      elements.live.hidden = false;
      this.scrollToBottom();
    },

    appendLiveChar(char) {
      elements.live.querySelector(".typed").append(char);
    },

    setTyping(isTyping) {
      elements.live.classList.toggle("is-typing", isTyping);
    },

    // Enter で確定：入力中の行を消し、確定済みの行として履歴に足す
    commitLive(input) {
      elements.live.hidden = true;
      elements.live.replaceChildren();
      elements.log.append(createCommandLine(input));
      this.scrollToBottom();
    },

    // スキップボタンと案内は演出中だけ出す
    setSkipVisible(isVisible) {
      elements.skip.hidden = !isVisible;
      elements.skipHint.hidden = !isVisible;
    },

    hideLive() {
      elements.live.hidden = true;
      elements.live.replaceChildren();
    },

    // 出力の入れ物を履歴に足して返す。行は呼び出し側が入れる
    beginOutput(output) {
      const container = createElement("div", { className: "output" });
      if (output.className) container.classList.add(output.className);
      elements.log.append(container);
      return container;
    },

    // コマンド行と出力をまとめて足す（アニメーションなし）
    appendEntry(input, output) {
      elements.log.append(createCommandLine(input));
      if (output.lines.length > 0) this.beginOutput(output).append(...output.lines);
      this.scrollToBottom();
    },

    appendNote(text) {
      elements.log.append(createElement("div", { className: "line note", text }));
      this.scrollToBottom();
    },

    clearLog() {
      elements.log.replaceChildren();
    },

    // 最後のプロンプトの後ろの入力欄を使えるようにする
    enableInput() {
      elements.input.disabled = false;
      elements.inputLine.hidden = false;
      this.scrollToBottom();
    },

    focusInput() {
      elements.input.focus({ preventScroll: true });
      this.scrollToBottom();
    },

    // 入力欄を空にする。空のときだけ、フォーカスがなければ入力位置にカーソルを出す（CSS）
    clearInput() {
      elements.input.value = "";
      this.updateInputState();
    },

    updateInputState() {
      elements.inputLine.toggleAttribute("data-empty", elements.input.value === "");
    },

    renderLangButtons(languages, onSelect) {
      const buttons = languages.map((lang) => {
        const button = createElement("button", {
          className: "lang-button",
          text: content.languages[lang],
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
    },

    // 言語によって変わる文言とラベルを反映する
    setTexts({ lang, skip, skipHint, inputLabel, langToggle }) {
      elements.skip.textContent = skip;
      elements.skipHint.textContent = skipHint;
      elements.input.setAttribute("aria-label", inputLabel);
      elements.langGroup.setAttribute("aria-label", langToggle);
      for (const button of elements.langGroup.querySelectorAll("button")) {
        button.setAttribute("aria-pressed", String(button.dataset.lang === lang));
      }
    },
  };
}
