// 初期化。各モジュールを組み立てるだけで、表示内容や描画の詳細は持たない。

import { applyLang, getLang, languages, setLang, t } from "./i18n.js";
import { createTerminal } from "./terminal.js";

const terminal = createTerminal();

function renderTexts() {
  terminal.setTexts({
    lang: getLang(),
    skip: t("skip"),
    skipHint: t("skipHint"),
    inputLabel: t("inputLabel"),
    langToggle: t("langToggle"),
  });
}

function changeLang(lang) {
  if (lang === getLang()) return;
  setLang(lang);
  renderTexts();
}

applyLang();
terminal.renderLangButtons(languages, changeLang);
renderTexts();
