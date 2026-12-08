import unittest

from pathlib import Path
from unittest.mock import Mock, patch

from src.parser import ForumParser
from src.database import DatabaseRepository


class TestForumParser(unittest.TestCase):

    def setUp(self):
        self.parser = ForumParser()

        fixture_path = (
            Path(__file__).parent
            / "fixtures"
            / "forum_page.html"
        )

        self.html = fixture_path.read_text(encoding="utf-8")

    def test_parse_html_success(self):
        result = self.parser._parse_html(self.html)

        expected = [
            {
                "id": 101,
                "name": "Alex",
                "message": "Hello, <b>world!</b>"
            },
            {
                "id": 102,
                "name": "Anna",
                "message": "Second comment"
            }
        ]

        self.assertEqual(result, expected)

    def test_parse_html_skip_invalid_comment(self):
        result = self.parser._parse_html(self.html)

        ids = [comment["id"] for comment in result]

        self.assertEqual(len(result), 2)
        self.assertNotIn(103, ids)

    def test_parse_html_empty_page(self):
        html = "<html><body></body></html>"

        result = self.parser._parse_html(html)

        self.assertEqual(result, [])

    @patch("src.parser.requests.get")
    def test_parse_page_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = self.html

        mock_get.return_value = mock_response

        url = "https://example.com/forum"

        result = self.parser.parse_page(url)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["id"], 101)
        self.assertEqual(result[0]["name"], "Alex")

        mock_get.assert_called_once_with(
            url,
            headers=self.parser.HEADERS,
            timeout=self.parser.timeout
        )

        mock_response.raise_for_status.assert_called_once()


