"""Web の入口。URL と Python の関数を結び付ける。"""

from pathlib import Path

from flask import Flask, render_template, request, send_from_directory

from commands import OPENING_COMMANDS, create_outputs_for_all_languages, list_completion_candidates
from content import LANGUAGES, SITE_DESCRIPTION, TERMINAL, UI_TEXT

PROJECT_DIRECTORY = Path(__file__).resolve().parent

# 既存の index.html・js/・css/ の配置を保つ。
app = Flask(__name__, template_folder=str(PROJECT_DIRECTORY), static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
app.json.ensure_ascii = False
app.json.sort_keys = False


def create_site_data() -> dict:
    """ページに埋め込む初期データ。初期画面と演出、補完で使う。"""
    opening_entries = []
    for command in OPENING_COMMANDS:
        opening_entries.append({
            "input": command,
            "outputs": create_outputs_for_all_languages(command),
        })

    return {
        "terminal": TERMINAL,
        "languages": LANGUAGES,
        "ui": UI_TEXT,
        "openingEntries": opening_entries,
        "completions": list_completion_candidates(),
    }


@app.get("/")
def show_portfolio():
    return render_template(
        "index.html",
        site_data=create_site_data(),
        site_description=SITE_DESCRIPTION,
        site_title=f'{TERMINAL["user"]}@{TERMINAL["host"]}: {TERMINAL["path"]}',
    )


@app.get("/js/<path:filename>")
def serve_javascript(filename):
    return send_from_directory(PROJECT_DIRECTORY / "js", filename)


@app.get("/css/<path:filename>")
def serve_stylesheet(filename):
    return send_from_directory(PROJECT_DIRECTORY / "css", filename)


@app.post("/api/command")
def respond_to_command():
    """JSON の入力を検査してから、コマンド処理に渡す。"""
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("command"), str):
        return {"error": "command must be a string"}, 400

    command = data["command"]
    if len(command) > 2000:
        return {"error": "command must be 2000 characters or fewer"}, 400

    return create_outputs_for_all_languages(command)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
