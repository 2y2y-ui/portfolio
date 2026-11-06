// Python が HTML に埋め込んだ JSON を、JavaScript のデータとして読み込む。
// 名前・作品・文言を変更するときは content.py を編集する。

const contentElement = document.querySelector("[data-site-content]");
export const content = JSON.parse(contentElement.textContent);
