"""コマンドに対応する表示データを作る。HTML や画面操作は扱わない。"""

from urllib.parse import urlsplit

from content import LANGUAGES, PROFILE, PROJECTS, UI_TEXT


def create_text_output(text: str) -> dict:
    """1行分の出力を作る。lines の内側のリストは、その行に並ぶ部品。"""
    return {"lines": [[{"text": text}]]}


def create_profile_output(language: str) -> dict:
    """whoami: 名前と一言紹介を、それぞれ1行で返す。"""
    return {
        "lines": [
            [{"text": PROFILE["name"][language]}],
            [{"text": PROFILE["tagline"][language]}],
        ]
    }


def is_http_url(url: str) -> bool:
    """ブラウザで開くリンクとして、http / https の絶対 URL だけを認める。"""
    if any(character.isspace() or character == "\\" for character in url):
        return False
    try:
        parsed_url = urlsplit(url)
        return parsed_url.scheme in ("http", "https") and bool(parsed_url.hostname)
    except ValueError:
        return False


def create_projects_output(language: str) -> dict:
    """ls projects: 各行に作品名と説明を並べる。"""
    lines = []
    for project in PROJECTS:
        project_label = {"text": f'{project["id"]}/'}
        if is_http_url(project["url"]):
            project_label["url"] = project["url"]

        description = {"text": project["description"][language]}
        lines.append([project_label, description])

    return {"lines": lines, "className": "columns"}


# 新しいコマンドを追加するときは、上に関数を書き、この辞書に登録する。
COMMAND_HANDLERS = {
    "whoami": create_profile_output,
    "ls projects": create_projects_output,
}

OPENING_COMMANDS = ["whoami", "ls projects"]


def create_command_output(command: str, language: str) -> dict:
    """入力を調べて、対応する出力を返す。OS のコマンドは実行しない。"""
    command = command.strip()
    if command == "":
        return {"lines": []}

    handler = COMMAND_HANDLERS.get(command)
    if handler is not None:
        return handler(language)

    message = UI_TEXT[language]["notFound"].format(command=command)
    return create_text_output(message)


def create_outputs_for_all_languages(command: str) -> dict:
    """両言語を返し、ブラウザが通信なしで表示言語を切り替えられるようにする。"""
    outputs = {}
    for language in LANGUAGES:
        outputs[language] = create_command_output(command, language)
    return outputs
