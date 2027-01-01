# Remaining Part: W1D2:
# Absolute imports vs Relative imports in Python:
## Absolute Import:
- An absolute import specifies the module's location from an import root.
```
from calculator import add, subtract

result = add(10, 20)

print(result)
```
Here:
- calculator is the module.
- add and subtract are functions.
- We import the functions directly instead of importing the entire module.

### Another Approach:
```
import calculator

result = calculator.add(10, 20)
print(result)
```
Import -> How you call the function
import calculator -> calculator.add()
from calculator import add -> add()

## Relative imports:
- Relative imports use dots to reference modules in relation to the current package.
```
from ..services.user_service import create_user
```
### Let's understand the dots.
Synax -> Meaning
. -> Current package
.. -> Parent package
... -> Two levels above the current package

### Another:
```
from .helpers import validate_user
```
- This means import helpers from the current package.
```
from ..database.connection import get_db
```
- This means move to the parent package and access database.connection.

# Differences:
Feature	- Absolute - Relative
Example	- from app.services import x - from ..services import x
Uses package root - Yes - No
Readability - Explicit origin - Shorter within packages
Refactoring - Often easier to understand - Can require adjusting dot paths
Common use - Application-wide imports - Imports within a package

# Task: Add this in another_file.py
```
import calculator


def main() -> None:
    result_add = calculator.add(10, 20)
    result_subtract = calculator.subtract(30, 10)
    result_multiply = calculator.multiply(10, 20)
    result_divide = calculator.divide(10, 20)

    print("Addition:", result_add)
    print("Subtraction:", result_subtract)
    print("Multiplication:", result_multiply)
    print("Division:", result_divide)


if __name__ == "__main__":
    main()
```
Then Run from eg:
```
uv run python another_file.py
```
## Notice:
```
if __name__ == "__main__":
    main()
```
- When Python executes another_file.py directly, its __name__ is set to "__main__".
- When another module imports it, its __name__ is normally "another_file".
- This prevents main() from executing automatically just because another module imports the file.