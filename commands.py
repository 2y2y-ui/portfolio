"""コマンドに対応する表示データを作る。HTML や画面操作は扱わない。

出力は {"lines": [行, 行, ...]} の形。1行は部品のリストで、部品は次のどれか。
    {"text": "文字"}                                … ただの文字
    {"text": "GitHub", "url": "https://..."}        … リンク
    {"text": "about", "command": "about"}           … クリックするとそのコマンドを実行する
    {"text": "背景", "className": "label"}           … 見た目の種類を指定した文字
出力全体には、次のキーを付けられる。
    "className": "columns" | "error"   … 2列表示 / 赤字
    "note": "文字"                      … 出力の後ろに付ける補足
    "clear": True                       … 画面を消す合図
"""

from urllib.parse import urlsplit

from content import ACTIVITIES, CONTACT, EXPERIENCE, HACKATHONS, LANGUAGES, PROFILE, PROJECTS, SKILLS, UI_TEXT


def create_text_output(text: str) -> dict:
    """1行分の出力を作る。lines の内側のリストは、その行に並ぶ部品。"""
    return {"lines": [[{"text": text}]]}


def create_blank_line() -> list:
    """段落の区切りに使う空行。"""
    return [{"text": ""}]


def is_http_url(url: str) -> bool:
    """ブラウザで開くリンクとして、http / https の絶対 URL だけを認める。"""
    if any(character.isspace() or character == "\\" for character in url):
        return False
    try:
        parsed_url = urlsplit(url)
        return parsed_url.scheme in ("http", "https") and bool(parsed_url.hostname)
    except ValueError:
        return False


def create_link_parts(links: list) -> list:
    """リンクの一覧を、1行に並べる部品にする。不正な URL は文字だけにする。"""
    parts = []
    for index, link in enumerate(links):
        if index > 0:
            parts.append({"text": "  "})
        part = {"text": link["label"]}
        if is_http_url(link["url"]):
            part["url"] = link["url"]
        parts.append(part)
    return parts


def create_command_hint_line(template: str, command: str) -> list:
    """案内文の {link} の位置に、クリックで実行できるコマンド名を入れた1行を作る。"""
    before, _, after = template.partition("{link}")
    parts = [{"text": before}, {"text": command, "command": command}, {"text": after}]
    return [part for part in parts if part["text"] != ""]


def create_not_found_output(language: str, command: str) -> dict:
    """登録されていない入力: 入力をそのまま示し、help で一覧が見られることを案内する。"""
    text = UI_TEXT[language]
    return {
        "lines": [
            [{"text": text["notFound"].format(command=command)}],
            create_command_hint_line(text["notFoundHint"], "help"),
        ]
    }


def create_help_output(language: str) -> dict:
    """help: コマンドと説明を2列で並べる。コマンド名はクリックで実行できる。"""
    lines = []
    for command, description in UI_TEXT[language]["help"].items():
        command_part = {"text": command}
        if "<" not in command:  # cat <name> は引数が必要なので、クリック対象にしない
            command_part["command"] = command
        lines.append([command_part, {"text": description}])
    return {"lines": lines, "className": "columns", "note": UI_TEXT[language]["helpHint"]}


def create_profile_output(language: str) -> dict:
    """whoami: 名前・所属・一言紹介を、それぞれ1行で返す。"""
    return {
        "lines": [
            [{"text": PROFILE["name"][language]}],
            [{"text": PROFILE["role"][language]}],
            [{"text": PROFILE["tagline"][language]}],
        ]
    }


def create_about_output(language: str) -> dict:
    """about: 自己紹介の段落を、空行で区切って返す。"""
    lines = []
    for index, paragraph in enumerate(PROFILE["about"][language]):
        if index > 0:
            lines.append(create_blank_line())
        lines.append([{"text": paragraph}])
    return {"lines": lines}


def create_projects_output(language: str) -> dict:
    """ls projects: 各行に作品名と説明を並べる。作品名はクリックで詳細を表示する。"""
    lines = []
    for project in PROJECTS:
        project_label = {"text": f'{project["id"]}/', "command": f'cat {project["id"]}'}
        description = {"text": project["description"][language]}
        lines.append([project_label, description])

    return {"lines": lines, "className": "columns", "note": UI_TEXT[language]["projectsHint"]}


def find_project(name: str):
    """cat に渡された名前から作品を探す。ls の表示どおり末尾に / が付いていてもよい。"""
    project_id = name.rstrip("/")
    for project in PROJECTS:
        if project["id"] == project_id:
            return project
    return None


def create_story_lines(item: dict, language: str) -> list:
    """背景・考えたこと・学んだことを、見出し付きで並べる。作品と活動で共通。"""
    text = UI_TEXT[language]
    lines = [
        [{"text": f'[{text["backgroundLabel"]}]', "className": "label"}],
        [{"text": item["background"][language]}],
        create_blank_line(),
        [{"text": f'[{text["thinkingLabel"]}]', "className": "label"}],
    ]
    for point in item["thinking"][language]:
        lines.append([{"text": f"- {point}"}])
    lines.append(create_blank_line())
    lines.append([{"text": f'[{text["learnedLabel"]}]', "className": "label"}])
    for point in item["learned"][language]:
        lines.append([{"text": f"- {point}"}])
    return lines


def create_project_detail_output(language: str, name: str) -> dict:
    """cat <name>: 作品の背景・考えたこと・学んだこと・技術・リンクを返す。"""
    project = find_project(name)
    if project is None:
        text = UI_TEXT[language]
        return {
            "lines": [
                [{"text": text["projectNotFound"].format(name=name)}],
                create_command_hint_line(text["projectNotFoundHint"], "ls projects"),
            ],
            "className": "error",
        }

    text = UI_TEXT[language]
    lines = [[{"text": f'# {project["title"][language]}', "className": "heading"}]]
    lines.extend(create_story_lines(project, language))
    lines.append(create_blank_line())
    lines.append([{"text": f'{text["techLabel"]} {", ".join(project["tech"])}', "className": "muted"}])
    if project["links"]:
        lines.append([{"text": f'{text["linksLabel"]} '}, *create_link_parts(project["links"])])
    return {"lines": lines}


def create_activities_output(language: str) -> dict:
    """activities: 開発以外の活動・実績を、作品と同じ形で返す。"""
    lines = []
    for index, activity in enumerate(ACTIVITIES):
        if index > 0:
            lines.append(create_blank_line())
        # 期間は見出しに括弧で入れず、次の行に分ける（活動名にも括弧があり、続くと読みにくいため）
        lines.append([{"text": f'# {activity["title"][language]}', "className": "heading"}])
        lines.append([{"text": activity["period"][language], "className": "muted"}])
        lines.extend(create_story_lines(activity, language))
    return {"lines": lines}


def create_labeled_lines(label: str, points: list) -> list:
    """[見出し] の下に、箇条書きを並べる。"""
    lines = [[{"text": f"[{label}]", "className": "label"}]]
    for point in points:
        lines.append([{"text": f"- {point}"}])
    return lines


def create_hackathons_output(language: str) -> dict:
    """hackathons: 参加した回ごとに、自分の課題・行動・結果を並べる。受賞した回は内容と評価も出す。"""
    text = UI_TEXT[language]
    lines = [[{"text": HACKATHONS["intro"][language]}]]
    for event in HACKATHONS["events"]:
        lines.append(create_blank_line())
        lines.append([{"text": f'# {event["title"][language]}', "className": "heading"}])
        lines.append([{"text": event["period"][language], "className": "muted"}])
        lines.append([{"text": f'[{text["motivationLabel"]}]', "className": "label"}])
        lines.append([{"text": event["motivation"][language]}])
        if "overview" in event:
            lines.append([{"text": f'[{text["overviewLabel"]}]', "className": "label"}])
            lines.append([{"text": event["overview"][language]}])
        lines.extend(create_labeled_lines(text["actionsLabel"], event["actions"][language]))
        if "feedback" in event:
            lines.extend(create_labeled_lines(text["feedbackLabel"], event["feedback"][language]))
        lines.extend(create_labeled_lines(text["outcomeLabel"], event["outcome"][language]))
    return {"lines": lines}


def create_experience_output(language: str) -> dict:
    """experience: 立場を見出し、期間を次の行にして、取り組みを箇条書きで返す。activities と同じ形。期間は省略できる。"""
    lines = []
    for index, experience in enumerate(EXPERIENCE):
        if index > 0:
            lines.append(create_blank_line())
        lines.append([{"text": f'# {experience["title"][language]}', "className": "heading"}])
        if "period" in experience:
            lines.append([{"text": experience["period"][language], "className": "muted"}])
        for point in experience["points"][language]:
            lines.append([{"text": f"- {point}"}])
    return {"lines": lines}


def create_skills_output(language: str) -> dict:
    """skills: 分類と内容を2列で並べる。"""
    lines = []
    for skill in SKILLS:
        lines.append([{"text": skill["category"]}, {"text": skill["items"][language]}])
    return {"lines": lines, "className": "columns"}


def create_contact_output(language: str) -> dict:
    """contact: 外部サービスへのリンクと、連絡方法の案内を返す。"""
    lines = []
    for link in CONTACT["links"]:
        lines.append([{"text": link["label"]}, *create_link_parts([{"label": link["url"], "url": link["url"]}])])
    return {"lines": lines, "className": "columns", "note": CONTACT["note"][language]}


def create_clear_output(language: str) -> dict:
    """clear: 画面の消去はブラウザ側で行う。Python は合図だけを返す。"""
    return {"lines": [], "clear": True}


# 新しいコマンドを追加するときは、上に関数を書き、この辞書に登録する。
COMMAND_HANDLERS = {
    "help": create_help_output,
    "whoami": create_profile_output,
    "about": create_about_output,
    "ls projects": create_projects_output,
    "activities": create_activities_output,
    "hackathons": create_hackathons_output,
    "experience": create_experience_output,
    "skills": create_skills_output,
    "contact": create_contact_output,
    "clear": create_clear_output,
}

# 「コマンド名 + 引数」の形で使うコマンド。関数は (language, 引数) を受け取る。
ARGUMENT_COMMAND_HANDLERS = {
    "cat": create_project_detail_output,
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

    name, _, argument = command.partition(" ")
    argument = argument.strip()
    argument_handler = ARGUMENT_COMMAND_HANDLERS.get(name)
    if argument_handler is not None and argument != "":
        return argument_handler(language, argument)

    return create_not_found_output(language, command)


def create_outputs_for_all_languages(command: str) -> dict:
    """両言語を返し、ブラウザが通信なしで表示言語を切り替えられるようにする。"""
    outputs = {}
    for language in LANGUAGES:
        outputs[language] = create_command_output(command, language)
    return outputs


def list_completion_candidates() -> list:
    """Tab 補完で使う候補。コマンド名と、cat に渡せる作品名。"""
    candidates = list(COMMAND_HANDLERS)
    candidates.extend(f'cat {project["id"]}' for project in PROJECTS)
    return candidates


# 未登録の入力用のひな形で、入力が入る位置の印。ブラウザがここを実際の入力に置き換える。
INPUT_PLACEHOLDER = "{input}"


def create_command_table() -> dict:
    """公開前に、全コマンドの出力を作っておく。ブラウザは通信せずに、ここから出力を探す。

    outputs:          入力 → 両言語の出力。空の入力（""）も含む
    notFound:         未登録の入力用のひな形
    argumentNotFound: 引数付きコマンドで、引数が見つからないとき用のひな形（コマンド名ごと）
    探し方は js/command-lookup.js に書き、create_command_output と同じ結果になるようにする。
    """
    outputs = {"": create_outputs_for_all_languages("")}
    for command in list_completion_candidates():
        outputs[command] = create_outputs_for_all_languages(command)

    not_found = {}
    argument_not_found = {name: {} for name in ARGUMENT_COMMAND_HANDLERS}
    for language in LANGUAGES:
        not_found[language] = create_not_found_output(language, INPUT_PLACEHOLDER)
        for name, handler in ARGUMENT_COMMAND_HANDLERS.items():
            argument_not_found[name][language] = handler(language, INPUT_PLACEHOLDER)

    return {
        "placeholder": INPUT_PLACEHOLDER,
        "outputs": outputs,
        "notFound": not_found,
        "argumentNotFound": argument_not_found,
    }
