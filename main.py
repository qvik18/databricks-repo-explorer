"""
Databricks Repo Explorer — Phase 1
Usage: python main.py <github-repo-url>
Example: python main.py https://github.com/modelcontextprotocol/servers
"""

import argparse
import os
import sys

from dotenv import load_dotenv

from explorer.file_detector import detect_important_files
from explorer.github_scanner import GitHubScanner

load_dotenv()


def print_summary(scanner: GitHubScanner, file_tree: list[str], important: dict) -> None:
    print()
    print("=" * 50)
    print(f"  REPOSITORY SUMMARY")
    print("=" * 50)
    print(f"  Repo   : {scanner.owner}/{scanner.repo_name}")
    print(f"  URL    : {scanner.repo_url}")
    print(f"  Files  : {len(file_tree)} total")
    print("=" * 50)

    found_any = False
    for category, files in important.items():
        if files:
            found_any = True
            print(f"\n  [{category.upper()}]")
            for path in files:
                print(f"    - {path}")

    if not found_any:
        print("\n  No standard files detected (README, requirements, package.json, etc.)")

    print()
    print("=" * 50)
    print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan a GitHub repository and detect important files."
    )
    parser.add_argument("repo_url", help="GitHub repository URL")
    args = parser.parse_args()

    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("[warning] GITHUB_TOKEN not set — you may hit rate limits for large repos.")

    print(f"\nScanning: {args.repo_url}")

    try:
        scanner = GitHubScanner(args.repo_url, token=token)
    except ValueError as e:
        print(f"[error] {e}")
        sys.exit(1)

    print("Fetching file tree from GitHub...")
    try:
        file_tree = scanner.get_file_tree()
    except Exception as e:
        print(f"[error] Could not fetch repo: {e}")
        sys.exit(1)

    print(f"Found {len(file_tree)} files. Detecting important ones...")
    important = detect_important_files(file_tree)

    print_summary(scanner, file_tree, important)


if __name__ == "__main__":
    main()
