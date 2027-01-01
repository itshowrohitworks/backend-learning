# Another file to import the calculator module:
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