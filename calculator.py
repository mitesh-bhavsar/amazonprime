"""Console calculator: add, subtract, multiply and divide."""

OPERATIONS = {
    "+": ("Add", lambda a, b: a + b),
    "-": ("Subtract", lambda a, b: a - b),
    "*": ("Multiply", lambda a, b: a * b),
    "/": ("Divide", lambda a, b: a / b),
}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator '{op}'. Use one of: {' '.join(OPERATIONS)}")
    if op == "/" and b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return OPERATIONS[op][1](a, b)


def read_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("Invalid number, try again.")


def main():
    print("Console Calculator")
    while True:
        print()
        for symbol, (name, _) in OPERATIONS.items():
            print(f"  {symbol}  {name}")
        print("  q  Quit")
        op = input("Choose operation: ").strip().lower()
        if op == "q":
            break
        if op not in OPERATIONS:
            print("Invalid choice.")
            continue
        a = read_number("First number: ")
        b = read_number("Second number: ")
        try:
            print(f"Result: {a:g} {op} {b:g} = {calculate(a, op, b):g}")
        except ZeroDivisionError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
