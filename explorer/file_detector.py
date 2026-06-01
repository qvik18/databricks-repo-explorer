def detect_important_files(file_tree: list[str]) -> dict[str, list[str]]:
    """
    Scan a flat list of repo file paths and group them by category.

    Returns a dict:
      {
        "documentation": [...],
        "dependencies": [...],
        "notebooks":    [...],
        "config":       [...],
      }
    """
    categories: dict[str, list[str]] = {
        "documentation": [],
        "dependencies": [],
        "notebooks": [],
        "config": [],
    }

    _DOC_NAMES = {"license", "license.md", "license.txt", "contributing.md", "changelog.md"}
    _DEP_NAMES = {
        "requirements.txt", "requirements-dev.txt", "pyproject.toml",
        "setup.py", "setup.cfg", "pipfile", "pipfile.lock",
        "package.json", "package-lock.json", "yarn.lock",
    }
    _CFG_NAMES = {
        "dockerfile", "docker-compose.yml", "docker-compose.yaml",
        ".env.example", ".env.sample", "claude.md",
    }

    for path in file_tree:
        filename = path.lower().split("/")[-1]

        if filename.startswith("readme"):
            categories["documentation"].append(path)
        elif filename in _DOC_NAMES:
            categories["documentation"].append(path)
        elif filename in _DEP_NAMES:
            categories["dependencies"].append(path)
        elif filename.endswith(".ipynb"):
            categories["notebooks"].append(path)
        elif filename in _CFG_NAMES:
            categories["config"].append(path)
        elif filename.endswith((".yml", ".yaml")) and ".github" in path.lower():
            categories["config"].append(path)

    return categories
