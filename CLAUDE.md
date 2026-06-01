# Databricks Repo Explorer

A beginner AI project that scans GitHub repositories, detects important files,
and (in Phase 2) uses Claude AI to summarize and explain what a repo does.

## Project Status

- **Phase 1 — COMPLETE**: GitHub scanner + file detector, console output
- **Phase 2 — TODO**: AI analysis with Claude API (README summary, topic detection)

## How to Run

```powershell
# Install dependencies (first time only)
pip install -r requirements.txt

# Run the scanner
python main.py https://github.com/owner/repo
```

## Environment Variables

Copy `.env.example` to `.env` and fill in your keys:

```
GITHUB_TOKEN=ghp_...        # GitHub PAT — avoids rate limits (get at github.com/settings/tokens)
ANTHROPIC_API_KEY=sk-ant-... # Needed for Phase 2 AI analysis (console.anthropic.com)
```

## Project Structure

```
databricks-repo-explorer/
├── main.py                  # Entry point
├── requirements.txt         # requests, python-dotenv (+ anthropic in Phase 2)
├── .env.example             # API key template
└── explorer/
    ├── github_scanner.py    # Calls GitHub API, returns flat file tree
    ├── file_detector.py     # Buckets files into: docs / deps / notebooks / config
    └── ai_analyzer.py       # (Phase 2) Sends data to Claude, returns summary
```

## Architecture

```
User provides GitHub URL
        ↓
GitHubScanner.get_file_tree()   — fetches all file paths via GitHub API
        ↓
detect_important_files()        — rules-based filter (no AI needed)
        ↓
(Phase 2) ai_analyzer.analyze() — Claude reads README + file list, returns:
                                    • plain-English summary
                                    • tech stack
                                    • AI/Databricks/MCP topic tags
                                    • top 5 files to read first
        ↓
Print to console + save to output/<repo-name>-report.md
```

## Phase 2 Implementation Notes

- New file: `explorer/ai_analyzer.py`
- Uses `anthropic` SDK: `client.messages.create(model="claude-sonnet-4-6", ...)`
- Fetch README with `scanner.get_file_content("README.md")` before calling analyzer
- Topic keywords to detect: `databricks`, `spark`, `mlflow`, `mcp`, `llm`, `anthropic`,
  `openai`, `langchain`, `transformers`, `pytorch`, `tensorflow`
- Output saved to `output/` folder (auto-created, git-ignored)

## Key Files to Know

| File | What it does |
|------|-------------|
| `main.py` | Orchestrates everything; start reading here |
| `explorer/github_scanner.py` | `GitHubScanner` class — wraps GitHub REST API |
| `explorer/file_detector.py` | `detect_important_files(file_tree)` — pure logic, no API calls |
