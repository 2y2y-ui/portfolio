// 初期化。各モジュールを組み立てるだけで、表示内容や描画の詳細は持たない。

import { config } from "./config.js";
import { applyLang, getLang, languages, setLang, t } from "./i18n.js";
import { estimateMaxDurationMs, playOpening } from "./opening.js";
import { createTerminal } from "./terminal.js";

const terminal = createTerminal();

// 画面の履歴は HTML ではなく「何を打ったか」のデータとして持つ（言語切り替えで描き直すため）
// 例: [{ input: "whoami", command: "whoami" }, { kind: "hint" }]
const history = [];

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

function completeOpening() {
  history.push({ kind: "hint" });
  terminal.appendNote(t("handoffHint"));
}

function startOpening() {
  const controller = new AbortController();
  playOpening({
    terminal,
    config,
    signal: controller.signal,
    onCommand: (command) => history.push({ input: command, command }),
  }).then((result) => {
    if (result === "completed") completeOpening();
  });
}

applyLang();
terminal.renderLangButtons(languages, changeLang);
renderTexts();

const estimatedMs = estimateMaxDurationMs(config);
if (estimatedMs > config.maxTotalMs) {
  console.warn(`Opening may take ${estimatedMs}ms (limit: ${config.maxTotalMs}ms)`);
}

terminal.startLive();
startOpening();
