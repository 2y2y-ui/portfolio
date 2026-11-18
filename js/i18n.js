// 表示言語の判定・保存・切り替え。

import { siteData } from "./site-data.js";
import { readStorage, writeStorage } from "./storage.js";

const STORAGE_KEY = "portfolio.lang";
export const languages = Object.keys(siteData.languages);

let current = resolveInitialLanguage();

// 保存された言語 → ブラウザの言語設定（ja で始まれば日本語）→ 英語 の順に決める
function resolveInitialLanguage() {
  const saved = readStorage(STORAGE_KEY);
  if (languages.includes(saved)) return saved;
  return (navigator.language || "").toLowerCase().startsWith("ja") ? "ja" : "en";
}

export function getCurrentLanguage() {
  return current;
}

export function setCurrentLanguage(lang) {
  if (!languages.includes(lang)) throw new Error(`Unsupported language: ${lang}`);
  current = lang;
  writeStorage(STORAGE_KEY, lang);
  updateDocumentLanguage();
}

export function updateDocumentLanguage() {
  document.documentElement.lang = current;
}

// siteData.ui の文言を引く
export function getUiText(key) {
  return siteData.ui[current][key];
}
