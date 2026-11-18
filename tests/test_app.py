"""Python とブラウザの受け渡しを確認する。外部サーバーは不要。"""

import json
import re
import unittest
from unittest.mock import patch

from app import app
from commands import COMMAND_HANDLERS, create_text_output
from content import CONTACT, HACKATHONS, PROFILE, PROJECTS, UI_TEXT


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def send_command(self, command):
        return self.client.post("/api/command", json={"command": command})

    def read_initial_data(self, html):
        match = re.search(r'<script[^>]*data-site-data>(.*?)</script>', html, re.S)
        self.assertIsNotNone(match)
        return json.loads(match.group(1))

    def test_initial_page_includes_both_languages_and_opening_outputs(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = self.read_initial_data(response.text)
        self.assertEqual(data["languages"], {"ja": "JA", "en": "EN"})
        entries = data["openingEntries"]
        self.assertEqual([entry["input"] for entry in entries], ["whoami", "ls projects"])
        for entry in entries:
            self.assertEqual(entry["outputs"], self.send_command(entry["input"]).json)
        self.assertIn("help", data["completions"])
        self.assertIn(f'cat {PROJECTS[0]["id"]}', data["completions"])

    def test_page_has_title_and_description_for_search_and_sharing(self):
        html = self.client.get("/").text
        self.assertIn("<title>yuki@portfolio: ~</title>", html)
        self.assertIn('<meta name="description"', html)
        self.assertIn('<meta property="og:description"', html)

    def test_profile_command_returns_localized_lines(self):
        response = self.send_command("whoami")
        self.assertEqual(response.status_code, 200)
        for language in ["ja", "en"]:
            with self.subTest(language=language):
                self.assertEqual(response.json[language]["lines"], [
                    [{"text": PROFILE["name"][language]}],
                    [{"text": PROFILE["role"][language]}],
                    [{"text": PROFILE["tagline"][language]}],
                ])

    def test_content_has_no_placeholder_left(self):
        for command in ["help", "whoami", "about", "ls projects", "activities", "experience", "skills", "contact"]:
            with self.subTest(command=command):
                self.assertNotIn("TODO", json.dumps(self.send_command(command).json, ensure_ascii=False))

    def test_projects_command_returns_clickable_names_and_descriptions(self):
        output = self.send_command("ls projects").json["ja"]
        self.assertEqual(output["className"], "columns")
        self.assertEqual(len(output["lines"]), len(PROJECTS))
        self.assertEqual(output["lines"][0], [
            {"text": f'{PROJECTS[0]["id"]}/', "command": f'cat {PROJECTS[0]["id"]}'},
            {"text": PROJECTS[0]["description"]["ja"]},
        ])
        self.assertEqual(output["note"], UI_TEXT["ja"]["projectsHint"])

    def test_cat_shows_project_details_with_or_without_trailing_slash(self):
        project = PROJECTS[0]
        output = self.send_command(f'cat {project["id"]}').json["en"]
        self.assertEqual(output["lines"][0][0]["text"], f'# {project["title"]["en"]}')
        texts = json.dumps(output, ensure_ascii=False)
        self.assertIn(project["background"]["en"], texts)
        for point in project["thinking"]["en"] + project["learned"]["en"]:
            self.assertIn(point, texts)
        self.assertIn(project["links"][0]["url"], texts)
        self.assertEqual(self.send_command(f'cat {project["id"]}/').json, self.send_command(f'cat {project["id"]}').json)

    def test_cat_reports_unknown_project_and_missing_argument(self):
        output = self.send_command("cat nothing").json["ja"]
        self.assertEqual(output["className"], "error")
        self.assertEqual(output["lines"][0][0]["text"], UI_TEXT["ja"]["projectNotFound"].format(name="nothing"))
        message = self.send_command("cat").json["en"]["lines"][0][0]["text"]
        self.assertEqual(message, UI_TEXT["en"]["notFound"].format(command="cat"))

    def test_unknown_command_shows_clickable_help_hint(self):
        hint_line = self.send_command("nothing").json["ja"]["lines"][1]
        commands = [part["command"] for part in hint_line if "command" in part]
        self.assertEqual(commands, ["help"])

    def test_unknown_project_shows_clickable_project_list_hint(self):
        hint_line = self.send_command("cat nothing").json["en"]["lines"][1]
        commands = [part["command"] for part in hint_line if "command" in part]
        self.assertEqual(commands, ["ls projects"])

    def test_help_lists_every_command_and_runs_them_on_click(self):
        output = self.send_command("help").json["en"]
        listed = [line[0]["text"] for line in output["lines"]]
        for command in COMMAND_HANDLERS:
            self.assertIn(command, listed)
        clickable = [line[0]["command"] for line in output["lines"] if "command" in line[0]]
        self.assertNotIn("cat <name>", clickable)
        for command in clickable:
            self.assertEqual(self.send_command(command).status_code, 200)

    def test_hackathons_show_every_event_with_its_own_challenge(self):
        output = self.send_command("hackathons").json["ja"]
        headings = [line[0]["text"] for line in output["lines"] if line and line[0].get("className") == "heading"]
        self.assertEqual(headings, [f'# {event["title"]["ja"]}' for event in HACKATHONS["events"]])
        labels = [line[0]["text"] for line in output["lines"] if line and line[0].get("className") == "label"]
        self.assertEqual(labels.count(f'[{UI_TEXT["ja"]["motivationLabel"]}]'), len(HACKATHONS["events"]))

    def test_activities_show_what_was_thought_and_learned(self):
        texts = json.dumps(self.send_command("activities").json["ja"], ensure_ascii=False)
        for label in ["backgroundLabel", "thinkingLabel", "learnedLabel"]:
            self.assertIn(UI_TEXT["ja"][label], texts)

    def test_contact_lists_links_and_clear_returns_signal(self):
        output = self.send_command("contact").json["ja"]
        urls = [part["url"] for line in output["lines"] for part in line if "url" in part]
        self.assertEqual(urls, [link["url"] for link in CONTACT["links"]])
        self.assertEqual(self.send_command("clear").json["en"], {"lines": [], "clear": True})

    def test_whitespace_is_ignored_and_empty_input_has_no_output(self):
        self.assertEqual(self.send_command("  whoami  ").json, self.send_command("whoami").json)
        self.assertEqual(self.send_command(" \t ").json, {"ja": {"lines": []}, "en": {"lines": []}})

    def test_unknown_commands_remain_literal_text(self):
        for command in ["WHOAMI", "constructor", '<img src=x onerror="alert(1)">', "$& {command}"]:
            with self.subTest(command=command):
                response = self.send_command(command)
                self.assertEqual(response.status_code, 200)
                message = response.json["en"]["lines"][0][0]["text"]
                self.assertEqual(message, UI_TEXT["en"]["notFound"].format(command=command))

    def test_new_python_command_is_available_without_javascript_changes(self):
        def create_greeting_output(language):
            return create_text_output("こんにちは" if language == "ja" else "Hello")

        with patch.dict(COMMAND_HANDLERS, {"hello": create_greeting_output}):
            response = self.send_command("hello")
        self.assertEqual(response.json["ja"]["lines"], [[{"text": "こんにちは"}]])
        self.assertEqual(response.json["en"]["lines"], [[{"text": "Hello"}]])

    def test_invalid_request_bodies_are_rejected(self):
        for body in [None, [], "whoami", {}, {"command": 123}, {"command": []}]:
            with self.subTest(body=body):
                response = self.client.post("/api/command", json=body)
                self.assertEqual(response.status_code, 400)
        response = self.client.post("/api/command", data="{", content_type="application/json")
        self.assertEqual(response.status_code, 400)

    def test_input_and_request_size_limits(self):
        self.assertEqual(self.send_command("x" * 2000).status_code, 200)
        self.assertEqual(self.send_command("x" * 2001).status_code, 400)
        self.assertEqual(self.send_command("x" * 20000).status_code, 413)

    def read_first_project_link(self, url):
        links = [{"label": "Link", "url": url}]
        with patch.dict(PROJECTS[0], {"links": links}):
            lines = self.send_command(f'cat {PROJECTS[0]["id"]}').json["en"]["lines"]
        return lines[-1][1]

    def test_project_links_allow_only_http_and_https(self):
        for url in ["https://example.com/project", "http://example.com/project"]:
            with self.subTest(url=url):
                self.assertEqual(self.read_first_project_link(url)["url"], url)
        for url in ["", "javascript:alert(1)", "data:text/html,hello", "/relative", "https://", "https://[bad"]:
            with self.subTest(url=url):
                self.assertNotIn("url", self.read_first_project_link(url))

    def test_initial_json_cannot_close_its_script_element(self):
        text = '</script><script>alert("example")</script>'
        with patch.dict(PROFILE["name"], {"ja": text}):
            html = self.client.get("/").text
        self.assertNotIn(text, html)
        data = self.read_initial_data(html)
        self.assertEqual(data["openingEntries"][0]["outputs"]["ja"]["lines"][0][0]["text"], text)

    def test_static_files_are_served_without_exposing_python_or_git_files(self):
        for url in ["/js/main.js", "/js/api.js", "/css/style.css"]:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                response.close()
        for url in ["/app.py", "/content.py", "/.git", "/js/../app.py", "/css/../content.py"]:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 404)


if __name__ == "__main__":
    unittest.main()
