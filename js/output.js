// Python が作った出力データを、画面に追加できる HTML 要素に変換する。
// コマンドの判定や文言の組み立ては commands.py が担当する。

import { createElement } from "./terminal.js";

function createOutputPart(part) {
  if (part.url) {
    const link = createElement("a", { className: part.className, text: part.text });
    link.href = part.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    return link;
  }

  // クリックでコマンドを実行する部品。実行は controller.js がクリックを受けて行う
  if (part.command) {
    const button = createElement("button", { className: "command-link", text: part.text });
    button.type = "button";
    button.dataset.command = part.command;
    return button;
  }

  return createElement("span", { className: part.className, text: part.text });
}

function createOutputLine(parts) {
  const line = createElement("div", { className: "line" });
  for (const part of parts) {
    line.append(createOutputPart(part));
  }
  return line;
}

// 出力データ（Python の Output）から、画面に追加する要素を作る
export function renderOutput(outputData) {
  return {
    lineElements: outputData.lines.map(createOutputLine),
    // 補足の一文は、2列表示の外に出したいので出力の後ろに別の要素として付ける
    noteElement: outputData.note
      ? createElement("div", { className: "line note", text: outputData.note })
      : null,
    className: outputData.className,
  };
}
