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