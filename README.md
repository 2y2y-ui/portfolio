# Python と JavaScript で作るポートフォリオ

ターミナル風の画面で自己紹介と作品を表示する、小さな Web サイトです。
Python が「何を表示するか」を決め、JavaScript が「画面にどう表示するか」を担当します。

## 起動する

Python 3.10 以上を使います。プロジェクトのフォルダーで、初回だけ次を実行します。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

起動します。

```sh
.venv/bin/python app.py
```

ブラウザで http://127.0.0.1:8000 を開きます。終了はターミナルで `Ctrl+C` です。
Windows では `.venv/bin/python` を `.venv\Scripts\python.exe` に読み替えてください。

このサイトは Python が HTML とコマンドの応答を作るため、`index.html` の直接表示や
`python -m http.server` では動きません。以前の静的ファイルだけの公開方法から、Python を動かせる環境への変更が必要です。
上のコマンドはローカル開発用です。公開するときは [Flask のデプロイ手順](https://flask.palletsprojects.com/en/stable/deploying/)に従います。

## 最初に読む順番

1. **`content.py`** — 名前・自己紹介・作品・経歴・スキル・連絡先と、日本語と英語の文言。内容の変更はまずここで行います。
2. **`commands.py`** — 入力されたコマンドに応じて、表示するデータを作ります。関数・条件分岐・繰り返しの練習に使えます。
3. **`app.py`** — URL と Python の関数を結び付け、HTML や JSON をブラウザへ返します。
4. **`js/api.js` → `js/output.js`** — Python に入力を送り、返ってきたデータを HTML 要素に変える流れです。
5. **`js/controller.js`** — 演出・入力・言語切り替えをまとめます。イベントと非同期処理を使うので、最後に読むのがおすすめです。

Python を編集したらサーバーを停止・再起動し、ブラウザを更新してください。
保存時の自動再起動を使う場合は、代わりに次のコマンドで起動できます。

```sh
.venv/bin/python -m flask --app app run --debug --port 8000
```

## 入力から表示まで

例えば `whoami` を入力して Enter を押すと、次の順に処理されます。

1. `handleInputKeydown()` が Enter を受け取り、`runCommand()` が入力を読み取ります（コマンド名のクリックも `runCommand()` を呼びます）。
2. `requestCommandOutputs()` が `/api/command` に `{"command": "whoami"}` を送ります。
3. Python の `respond_to_command()` が入力を検査します。
4. `create_command_output()` が登録された関数を選び、`create_profile_output()` が名前と紹介を返します。
5. JavaScript の `renderOutput()` がデータを HTML 要素に変え、`appendCommandAndOutput()` が画面へ追加します。

Python の出力は HTML ではなく、辞書とリストです。例えば1行の挨拶は次の形です。

```python
{"lines": [[{"text": "こんにちは"}]]}
```

`lines` は行の一覧です。内側のリストは、同じ行に並べる文字やリンクの一覧です。
Python の辞書は JSON という形式で送られ、JavaScript のオブジェクトとして受け取れます。

日英両方の出力を一度に返すので、言語切り替え時に過去のコマンドを再送信する必要がありません。
最初の演出用データも Python が HTML に埋め込み、演出中の通信待ちを避けています。
HTML 内の `{{ site_data | tojson }}` は、そのデータを安全に埋め込むための Jinja テンプレートです。

## 練習：hello コマンドを追加する

`commands.py` の `COMMAND_HANDLERS` より上に、関数を追加します。

```python
def create_greeting_output(language: str) -> dict:
    if language == "ja":
        return create_text_output("こんにちは")
    return create_text_output("Hello")
```

`language: str` は「言語を文字列で受け取る」、`-> dict` は「辞書を返す」という型の目印です。
続けて、既存の `COMMAND_HANDLERS` に1行追加します。

```python
COMMAND_HANDLERS = {
    "whoami": create_profile_output,
    "ls projects": create_projects_output,
    "hello": create_greeting_output,
}
```

サーバーを再起動して `hello` と入力し、日本語・英語の両方で確かめます。
この追加に JavaScript の編集は必要ありません。
演出にも含めたい場合は `OPENING_COMMANDS` に `"hello"` を加えます。
演出が長くなるので、`js/config.js` の時間設定も確認してください。

## 使えるコマンド

| コマンド | 内容 |
|---|---|
| `help` | コマンドの一覧 |
| `whoami` | 名前・所属・一言紹介 |
| `about` | 自己紹介 |
| `ls projects` | 作品の一覧 |
| `cat <名前>` | 作品の詳細（例: `cat bio-strategy`） |
| `activities` | 開発以外の活動・実績 |
| `hackathons` | ハッカソンの参加歴 |
| `experience` | 経歴 |
| `skills` | スキル |
| `contact` | 連絡先 |
| `clear` | 画面を消去 |

出力の部品に `"command"` を付けると、クリックでそのコマンドを実行するボタンになります（`help` や `ls projects` で使用）。
`cat` のように引数を取るコマンドは `ARGUMENT_COMMAND_HANDLERS` に登録します。
入力欄では Tab で補完、↑↓ で過去の入力を呼び出せます。

## 命名と役割分担

- Python の関数は `create_profile_output` のように `snake_case`、JavaScript は `renderOutput` のように `camelCase` で書きます。
- `create_...` はデータや要素を作る、`request...` は通信する、`append...` は画面に追加する、という動詞で処理を区別します。
- 表示内容は `content.py`、コマンドの判定は `commands.py` に集めます。`js/site-data.js` は Python が埋め込んだデータを読む窓口です。
- 色や配置は `css/style.css`、演出の時間は `js/config.js` で変更します。
- コマンド欄は登録した表示処理だけを呼びます。PC のシェルコマンドを実行する機能ではありません。

## 確認する

```sh
.venv/bin/python -m unittest discover -s tests -v
```

出力内容、日英切り替え用データ、不正な入力、リンク、HTML へのデータ埋め込みを確認します。
ブラウザでは、初回の演出・クリックやキーでのスキップ・コマンド入力・言語切り替えを確認します。
演出をもう一度見るには http://127.0.0.1:8000/?intro=1 を開きます。
OS の「動きを減らす」設定は、`intro=1` より優先します。

通信中は入力欄を一時的に無効にし、10秒で応答がなければ失敗として案内します。
その後は再入力できます。

Flask 自体の学習には [公式 Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)も参照できます。
