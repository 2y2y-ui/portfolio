// Python（app.py の create_site_data()）が HTML に埋め込んだ初期データを読み込む。
// 名前・作品・文言を変更するときは content.py を編集する。

const siteDataElement = document.querySelector("[data-site-data]");
export const siteData = JSON.parse(siteDataElement.textContent);
