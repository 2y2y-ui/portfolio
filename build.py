"""公開用のファイルを dist/ に書き出す。GitHub Pages は dist/ の中身だけを配信する。

ページは app.py と同じ処理で描画するので、手元で確認したものと同じ HTML になる。
使い方: python build.py
"""

import shutil
from pathlib import Path

from app import PROJECT_DIRECTORY, app

OUTPUT_DIRECTORY = PROJECT_DIRECTORY / "dist"
# ブラウザが読むファイルだけを置く。Python のファイルや .git は公開しない
STATIC_DIRECTORIES = ["js", "css", "muscat-ai"]


def build(output_directory: Path = OUTPUT_DIRECTORY) -> None:
    response = app.test_client().get("/")
    if response.status_code != 200:
        raise RuntimeError(f"Could not render the page: {response.status_code}")

    if output_directory.exists():
        shutil.rmtree(output_directory)
    output_directory.mkdir(parents=True)
    (output_directory / "index.html").write_text(response.get_data(as_text=True), encoding="utf-8")
    for name in STATIC_DIRECTORIES:
        shutil.copytree(PROJECT_DIRECTORY / name, output_directory / name)


if __name__ == "__main__":
    build()
    print(f"Wrote {OUTPUT_DIRECTORY}")
