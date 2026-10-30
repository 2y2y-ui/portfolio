// 画面に出す文言とデータ。中身の差し替えはこのファイルだけで済むようにしている。
// TODO: の付いた値は本人があとで差し替える。

export const content = {
  // コマンド名・プロンプト・タイトルは、どちらの言語でも英語のまま
  terminal: {
    user: "guest",
    host: "portfolio",
    path: "~",
  },
  languages: {
    ja: "JA",
    en: "EN",
  },
  profile: {
    name: { ja: "TODO: 名前", en: "TODO: Name" },
    tagline: { ja: "TODO: 一言紹介", en: "TODO: One-line intro" },
  },
  projects: [
    {
      id: "project-a", // 表示名（ディレクトリ名風）。英小文字とハイフン
      description: { ja: "TODO: 一行説明", en: "TODO: One-line description" },
      url: "", // 任意。空なら文字だけ、あればリンクにする
    },
    {
      id: "project-b",
      description: { ja: "TODO: 一行説明", en: "TODO: One-line description" },
      url: "",
    },
    {
      id: "project-c",
      description: { ja: "TODO: 一行説明", en: "TODO: One-line description" },
      url: "",
    },
  ],
  ui: {
    ja: {
      skip: "スキップ",
      skipHint: "クリックかキー入力でスキップ",
      handoffHint: "whoami / ls projects を入力できます（ほかのコマンドは準備中です）",
      notFound: "command not found: {cmd}（このコマンドは準備中です）",
      inputLabel: "コマンドを入力",
      langToggle: "表示言語",
    },
    en: {
      skip: "Skip",
      skipHint: "Click or press any key to skip",
      handoffHint: "Try whoami or ls projects (more commands coming soon)",
      notFound: "command not found: {cmd} (coming soon)",
      inputLabel: "Enter a command",
      langToggle: "Language",
    },
  },
};
