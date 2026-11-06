"""Python とブラウザの受け渡しを確認する。外部サーバーは不要。"""

import json
import re
import unittest
from unittest.mock import patch

from app import app
from commands import COMMAND_HANDLERS, create_text_output
from content import PROFILE, PROJECTS


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def send_command(self, command):
        return self.client.post("/api/command", json={"command": command})

    def read_initial_data(self, html):
        match = re.search(r'<script[^>]*data-site-content>(.*?)</script>', html, re.S)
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

    def test_profile_command_returns_localized_lines(self):
        response = self.send_command("whoami")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["ja"]["lines"], [
            [{"text": "TODO: 名前"}], [{"text": "TODO: 一言紹介"}],
        ])
        self.assertEqual(response.json["en"]["lines"], [
            [{"text": "TODO: Name"}], [{"text": "TODO: One-line intro"}],
        ])

    def test_projects_command_returns_names_and_descriptions_in_columns(self):
        output = self.send_command("ls projects").json["ja"]
        self.assertEqual(output["className"], "columns")
        self.assertEqual(len(output["lines"]), 3)
        self.assertEqual(output["lines"][0], [
            {"text": "project-a/"}, {"text": "TODO: 一行説明"},
        ])

    def test_whitespace_is_ignored_and_empty_input_has_no_output(self):
        self.assertEqual(self.send_command("  whoami  ").json, self.send_command("whoami").json)
        self.assertEqual(self.send_command(" \t ").json, {"ja": {"lines": []}, "en": {"lines": []}})

    def test_unknown_commands_remain_literal_text(self):
        for command in ["WHOAMI", "constructor", '<img src=x onerror="alert(1)">', "$& {command}"]:
            with self.subTest(command=command):
                response = self.send_command(command)
                self.assertEqual(response.status_code, 200)
                message = response.json["en"]["lines"][0][0]["text"]
                self.assertEqual(message, f"command not found: {command} (coming soon)")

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

    def test_project_links_allow_only_http_and_https(self):
        for url in ["https://example.com/project", "http://example.com/project"]:
            with self.subTest(url=url), patch.dict(PROJECTS[0], {"url": url}):
                label = self.send_command("ls projects").json["en"]["lines"][0][0]
                self.assertEqual(label["url"], url)
        for url in ["", "javascript:alert(1)", "data:text/html,hello", "/relative", "https://", "https://[bad"]:
            with self.subTest(url=url), patch.dict(PROJECTS[0], {"url": url}):
                label = self.send_command("ls projects").json["en"]["lines"][0][0]
                self.assertNotIn("url", label)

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
