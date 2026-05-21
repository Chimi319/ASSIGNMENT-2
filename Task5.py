"""Task 5: Stack-based bracket checker."""


def check_balanced_brackets(expression):
    """Return True if the expression has balanced brackets using a list stack."""
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


def main():
    expression = input("Enter bracket expression: ").strip()
    result = check_balanced_brackets(expression)
    print(f"Balanced Brackets: {'Yes' if result else 'No'}")


if __name__ == "__main__":
    main()
