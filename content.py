"""画面に出す内容。最初の練習では、このファイルの TODO を変更する。"""

TERMINAL = {"user": "guest", "host": "portfolio", "path": "~"}
LANGUAGES = {"ja": "JA", "en": "EN"}

PROFILE = {
    "name": {"ja": "TODO: 名前", "en": "TODO: Name"},
    "tagline": {"ja": "TODO: 一言紹介", "en": "TODO: One-line intro"},
}

PROJECTS = [
    {
        "id": "project-a",
        "description": {"ja": "TODO: 一行説明", "en": "TODO: One-line description"},
        "url": "",  # 空なら文字だけ。http / https の URL があればリンクにする。
    },
    {
        "id": "project-b",
        "description": {"ja": "TODO: 一行説明", "en": "TODO: One-line description"},
        "url": "",
    },
    {
        "id": "project-c",
        "description": {"ja": "TODO: 一行説明", "en": "TODO: One-line description"},
        "url": "",
    },
]

# 辞書のキーは、JavaScript の getUiText() からも参照する。
UI_TEXT = {
    "ja": {
        "skip": "スキップ",
        "skipHint": "クリックかキー入力でスキップ",
        "handoffHint": "whoami / ls projects を入力できます（ほかのコマンドは準備中です）",
        "notFound": "command not found: {command}（このコマンドは準備中です）",
        "inputLabel": "コマンドを入力",
        "langToggle": "表示言語",
        "loading": "コマンドを確認しています…",
        "requestFailed": "応答を取得できませんでした。少し待って、もう一度入力してください。",
    },
    "en": {
        "skip": "Skip",
        "skipHint": "Click or press any key to skip",
        "handoffHint": "Try whoami or ls projects (more commands coming soon)",
        "notFound": "command not found: {command} (coming soon)",
        "inputLabel": "Enter a command",
        "langToggle": "Language",
        "loading": "Checking the command…",
        "requestFailed": "Could not get a response. Please wait a moment and enter the command again.",
    },
}
