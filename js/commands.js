// コマンド名 → 出力を作る関数 の対応表。演出（opening.js）も入力欄もここを参照する。
// コマンドを増やすときは commands に足す（文言は content.js に置く）。

/**
 * コマンドの出力。演出では lines を1行ずつ、入力時はまとめて表示する。
 * @typedef {object} CommandOutput
 * @property {HTMLElement[]} lines 1行ずつの要素
 * @property {string} [className] 出力全体に付けるクラス（例: "columns" で列を揃える）
 */

import { content } from "./content.js";
import { format, pick, t } from "./i18n.js";
import { createElement } from "./terminal.js";

function line(...children) {
  const element = createElement("div", { className: "line" });
  element.append(...children);
  return element;
}

function isHttpUrl(url) {
  try {
    return ["http:", "https:"].includes(new URL(url).protocol);
  } catch {
    return false;
  }
}

// url があれば名前をリンクにする。javascript: などは許さない
function projectName(project) {
  const label = `${project.id}/`;
  if (!isHttpUrl(project.url)) return createElement("span", { text: label });
  const link = createElement("a", { text: label });
  link.href = project.url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  return link;
}

/** @type {Record<string, () => CommandOutput>} */
export const commands = {
  whoami: () => ({
    lines: [line(pick(content.profile.name)), line(pick(content.profile.tagline))],
  }),

  // 本物の ls は名前だけを出すが、採用担当者に伝わるよう一行説明を付けている
  "ls projects": () => ({
    className: "columns",
    lines: content.projects.map((project) =>
      line(projectName(project), createElement("span", { text: pick(project.description) })),
    ),
  }),
};

/**
 * 大文字・小文字は区別する（本物のシェルと同じ）
 * @param {string} command 前後の空白を除いた入力
 * @returns {CommandOutput}
 */
export function runCommand(command) {
  if (command === "") return { lines: [] };
  // "constructor" など Object.prototype の名前を拾わないよう、自前のキーだけを見る
  if (Object.hasOwn(commands, command)) return commands[command]();
  return { lines: [line(format(t("notFound"), { cmd: command }))] };
}
