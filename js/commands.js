// Python が作った出力データを、画面に追加できる HTML 要素に変換する。
// コマンドの判定や文言の組み立ては commands.py が担当する。

import { createElement } from "./terminal.js";

function createOutputPart(part) {
  if (!part.url) return createElement("span", { text: part.text });

  const link = createElement("a", { text: part.text });
  link.href = part.url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  return link;
}

function createOutputLine(parts) {
  const line = createElement("div", { className: "line" });
  for (const part of parts) {
    line.append(createOutputPart(part));
  }
  return line;
}

export function createCommandOutput(outputData) {
  return {
    lines: outputData.lines.map(createOutputLine),
    className: outputData.className,
  };
}
