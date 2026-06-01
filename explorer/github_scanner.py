import re
import requests


class GitHubScanner:
    """Fetches the file tree and raw file contents from a public GitHub repo."""

    BASE_URL = "https://api.github.com"

    def __init__(self, repo_url: str, token: str = None):
        self.repo_url = repo_url
        self.owner, self.repo_name = self._parse_url(repo_url)
        self.headers = {"Accept": "application/vnd.github+json"}
        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def _parse_url(self, url: str) -> tuple[str, str]:
        """Extract owner and repo name from a GitHub URL."""
        match = re.search(r"github\.com/([^/]+)/([^/\s]+?)(?:\.git)?/?$", url)
        if not match:
            raise ValueError(f"Not a valid GitHub URL: {url}")
        return match.group(1), match.group(2)

    def get_file_tree(self) -> list[str]:
        """Return a flat list of every file path in the repo (no directories)."""
        url = f"{self.BASE_URL}/repos/{self.owner}/{self.repo_name}/git/trees/HEAD?recursive=1"
        response = requests.get(url, headers=self.headers, timeout=15)
        response.raise_for_status()
        data = response.json()
        return [item["path"] for item in data.get("tree", []) if item["type"] == "blob"]

    def get_file_content(self, path: str, max_bytes: int = 50_000) -> str:
        """Fetch raw text content of a file. Returns empty string on failure."""
        url = f"https://raw.githubusercontent.com/{self.owner}/{self.repo_name}/HEAD/{path}"
        response = requests.get(url, headers=self.headers, timeout=15)
        if response.status_code == 200:
            return response.text[:max_bytes]
        return ""
