import requests
from bs4 import BeautifulSoup

from src.database import DatabaseRepository

class ForumParser:
    HEADERS = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "text/html",
        "Accept-Language": "en-US,en;q=0.9"
    }

    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def _get_html(self, url: str) -> str:
        response = requests.get(
            url,
            headers=self.HEADERS,
            timeout=self.timeout
        )

        response.raise_for_status()
        return response.text

    def _parse_html(self, html: str) -> list[dict]:
        soup = BeautifulSoup(html, "lxml")

        comments = soup.select("tr.athing.comtr")

        parsed_data = []

        for comment in comments:
            comment_id = comment.get("id")
            author = comment.select_one(
                '.comhead a[href^="user?id="]'
            )
            message = comment.select_one(".commtext")

            if not comment_id or author is None or message is None:
                continue

            if not comment_id.isdigit():
                continue

            parsed_data.append({
                "id": int(comment_id),
                "name": author.get_text(strip=True),
                "message": message.decode_contents().strip()
            })

        return parsed_data

    def parse_page(self, url: str) -> list[dict]:
        html = self._get_html(url)
        return self._parse_html(html)



    def save_to_db(
            self,
            parsed_data: list[dict],
            repository: DatabaseRepository
    ) -> dict:

        added = 0
        updated = 0
        skipped = 0

        for comment in parsed_data:
            existing = repository.get_by_id(comment["id"])

            if existing is None:
                repository.add(
                    comment["id"],
                    comment["name"],
                    comment["message"]
                )
                added += 1

            elif existing["message"] != comment["message"]:
                repository.update(
                    comment["id"],
                    comment["message"]
                )
                updated += 1

            else:
                skipped += 1

        return {
            "added": added,
            "updated": updated,
            "skipped": skipped
        }