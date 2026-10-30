// 表示言語の判定・保存・切り替え。

import { content } from "./content.js";
import { readStorage, writeStorage } from "./storage.js";

const STORAGE_KEY = "portfolio.lang";
export const languages = Object.keys(content.languages);

let current = detectLang();

// 保存された言語 → ブラウザの言語設定（ja で始まれば日本語）→ 英語 の順に決める
function detectLang() {
  const saved = readStorage(STORAGE_KEY);
  if (languages.includes(saved)) return saved;
  return (navigator.language || "").toLowerCase().startsWith("ja") ? "ja" : "en";
}

export function getLang() {
  return current;
}

export function setLang(lang) {
  if (!languages.includes(lang)) throw new Error(`Unsupported language: ${lang}`);
  current = lang;
  writeStorage(STORAGE_KEY, lang);
  applyLang();
}

export function applyLang() {
  document.documentElement.lang = current;
}

// content.ui の文言を引く
export function t(key) {
  return content.ui[current][key];
}

// { ja: "...", en: "..." } から今の言語の値を取り出す
export function pick(localized) {
  return localized[current];
}

// "{cmd}" のような差し込み位置を置き換える。
// 置換文字列に "$&" などが含まれても特別扱いされないよう、関数で渡す。
export function format(template, values) {
  return template.replace(/\{(\w+)\}/g, (match, name) =>
    Object.hasOwn(values, name) ? String(values[name]) : match,
  );
}
