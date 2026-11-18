"""手元で確認するための Web サーバー。公開用のページも、ここで描画したものを build.py が書き出す。

公開先（GitHub Pages）では Python は動かない。そのため、コマンドの出力はすべて
ページを描画するときに作って埋め込み、ブラウザはその中から探す。
"""

from pathlib import Path

from flask import Flask, render_template, send_from_directory

from commands import OPENING_COMMANDS, create_command_table, create_outputs_for_all_languages, list_completion_candidates
from content import CONTACT, LANGUAGES, SITE_DESCRIPTION, SITE_TITLE, SITE_URL, TERMINAL, UI_TEXT

PROJECT_DIRECTORY = Path(__file__).resolve().parent

# 既存の index.html・js/・css/ の配置を保つ。
app = Flask(__name__, template_folder=str(PROJECT_DIRECTORY), static_folder=None)
app.json.ensure_ascii = False
app.json.sort_keys = False


def create_site_data() -> dict:
    """ページに埋め込むデータ。演出、コマンドの出力、補完で使う。"""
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
        "commandTable": create_command_table(),
    }


@app.get("/")
def show_portfolio():
    return render_template(
        "index.html",
        site_data=create_site_data(),
        site_title=SITE_TITLE,
        site_description=SITE_DESCRIPTION,
        site_url=SITE_URL,
        contact_links=CONTACT["links"],
    )


@app.get("/js/<path:filename>")
def serve_javascript(filename):
    return send_from_directory(PROJECT_DIRECTORY / "js", filename)


@app.get("/css/<path:filename>")
def serve_stylesheet(filename):
    return send_from_directory(PROJECT_DIRECTORY / "css", filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
