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

  return {
    elements,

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
