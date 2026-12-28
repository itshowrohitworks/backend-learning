# Week 1 Day 1 Notes: Basic Setup:
# 1. project.toml file:
- It is a standardized Python project configuration file.
- contains: [project], dependecies, [tool.uv]

## a. [project]:
- Contains project metadata such as name, description, version, readme, requires-python, and dependecies.

## b. dependencies:
- These are the packages our application requires.

```
dependencies = [
    "fastapi",
    "pydantic-settings",
    "uvicorn[standard]",
]
```
- The square brackets specify optional dependency extras.
- The standard extra installs additional useful components, including performance and development-related server dependencies.

## c. [tools.uv]:
- This section configures the uv package manager.
### uv handles:
- Installing dependencies.
- Creating virtual environments.
- Resolving package versions.
- Maintaining reproducible environments.
- Running Python commands.

# 2. uv lock file:
- Records resolved dependency versions.

# 3. venv:
- An isolated Python environment for this project.
- Check env:
```
uv run python -c "import sys; print(sys.executable)"
```

# 4. .gitignore:
- .gitignore is a configuration file that tells Git which untracked files and directories to ignore.
```

# Python cache files
__pycache__/
*.py[cod]
*$py.class

# Virtual environments
.venv/
venv/
env/

# Environment variables and secrets
.env
.env.*
!.env.example

# Testing and coverage
.pytest_cache/
.coverage
htmlcov/

# Logs
*.log
logs/

# Editor settings
.vscode/
.idea/

# Operating system files
.DS_Store
Thumbs.db

# Build artifacts
build/
dist/
*.egg-info/
```

## Example files: .env and .env.example:
- Note: use ! as a prefix in .env.example:
### a. .env:
- Contains actual credentials.
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost/db
JWT_SECRET=actual-secret
```
### b. .env.examples:
- Contains placeholders.
```
DATABASE_URL=postgresql+asyncpg://username:password@localhost/database
JWT_SECRET=replace-with-your-secret
```
- The first should never be committed.
- The second should be committed so other developers understand which environment variables they need.
- Never put real passwords, tokens or API keys in .env.example.

## Removing git index:
```
git rm --cached .env
```
- It removes it from Git's index without deleting your local file.