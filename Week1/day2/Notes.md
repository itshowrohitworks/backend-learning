# W1D2:
# Understand Python packages and __init__.py file:
## Python module:
- A module is simply a Python file that contains reusable code.
- eg: calculator.py file:
```
# Calculator Module:
def add(a: int, b: int) -> int:
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def divide(a: int, b: int) -> float:
    return a / b
```

- eg: another_file.py: To resue the calculator func:
```
# Another file to import the calculator module:
from calculator import add, subtract, multiply, divide

print(add(1, 2))
print(subtract(1, 2))
print(multiply(1, 2))
print(divide(1, 2))
```
## Python package:
- A package is a way to organize related Python modules into a directory hierarchy.
- eg:
```
backend-learning/
│
├── main.py
│
└── app/
    ├── __init__.py
    ├── users/
    │   ├── __init__.py
    │   ├── routes.py
    │   └── service.py
    │
    └── database/
        ├── __init__.py
        └── connection.py
```
### Concept -> Example:
Module -> routes.py
Package	-> users/
Subpackage -> database/
Application entry point -> main.py
- A package helps organize code according to responsibilities.

## __init__.py file:
- __init__.py is a special Python file used in regular packages.
- Traditionally, it tells Python that a directory should be treated as a package.
- It can also contain initialization code or expose selected objects from the package.

# Absolute imports vs relative imports:
## Absolute imports:
```
from app.users.service import create_user
```
- This specifies the package path from the application's import root.

## Relative imports:
```
from .service import create_user
```
- This imports from the current package.
```
from ..database.connection import get_db
```
- Here, .. moves one package level upward.

# Why modular architecture matters?
- This is related to the Separation of Concerns principle: different parts of a system should handle different responsibilities.
## It improves:
- Maintainability.
- Testing.
- Code reuse.
- Collaboration.
- Debugging.
- Scalability of development.
## Note:
- Modular code does not automatically mean microservices. These modules can all run inside one Python application.

# How Python finds modules:
- We know how to import calculator function:
```
import calculator
```
## But how does Python know where calculator.py is located?
- Python doesn't magically search your entire computer. It follows a specific search mechanism. This is where sys.path comes in.

## sys.path:
- sys.path is a list of directories Python searches when resolving imports.
- eg:
```
import sys

print(sys.path)
```
## Location -> Purpose
1. '' -> Current working directory in common Python invocation modes
2. Standard library paths -> Built-in Python modules
3. site-packages -> Installed third-party packages
4. Additional paths -> Locations added through Python configuration or *PYTHONPATH*

# Current directory vs project root:
Consider this structure:
```
backend-learning/
│
├── Week1/
│   ├── day1/
│   │   └── main.py
│   │
│   └── day2/
│       ├── app/
│       │   └── __init__.py
│       │
│       └── eg/
│           ├── calculator.py
│           └── another_file.py
│
├── pyproject.toml
└── uv.lock
```
## Imagine running Python from two different locations:
### Scenario A: From Week1/day2/eg
```
uv run python -c "import calculator"
```
- Python can find calculator.py because it is in the current directory.

### Scenario B: From the repository root
```
uv run python -c "import calculator"
```
Output:
```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'calculator'
```
- This failed because the eg directory is not automatically searched just because it exists somewhere inside your repository.

# Breaking down your sys.path:
Path ->	What it represents
python312.zip -> Python standard library archive location
DLLs -> Windows dynamic-link libraries
Lib -> Python standard library
Python installation directory -> Python runtime installation
.venv -> Your project's virtual environment
.venv/Lib/site-packages -> Third-party installed packages
backend-learning/src -> Your project's source directory

## A. Python standard library:
- This contains Python's built-in modules.
```
import os
import sys
import json
import math
import pathlib
```
## B. Virtual environment:
```
backend-learning\.venv\Lib\site-packages
```
- eg:
```
import fastapi
import pydantic
import uvicorn
```
- This is where packages installed into your project environment are available.

## C. Your src directory:
```
backend-learning\src
```
- This is a common Python project organization pattern called the src layout.
- uv project configuration makes the src directory available for Python imports.

## Note:
- *-c* command -> The current working directory.

# PYTHONPATH:
- There is another way to tell Python where to find modules.
- It's called the PYTHONPATH environment variable.
- eg: in pws
```
$env:PYTHONPATH = "D:\Multimedia\Work\backend-learning\Week1\day2\eg"

uv run python -c "import calculator; print(calculator.__file__)"
```
- Now Python can find calculator.py even when you run the command from the repository root.
- Because we've explicitly added its directory to the module search path.

# python file.py vs python -m:
- Python provides two common ways to execute code.
Command	-> Meaning
- python main.py -> Execute a file directly
- python -m package.module -> Execute a module through Python's module system
- eg:
```
uv run python -m http.server 8000
```
- This starts Python's built-in HTTP server.
- The -m flag tells Python to locate and execute a module rather than treating the argument as a file path.

# Summary: W1D2:
1. sys.path — where Python searches for imports.
2. site-packages — where installed dependencies live.
3. PYTHONPATH — an environment variable for adding import locations.
4. python -m — executes a module using Python's module system.