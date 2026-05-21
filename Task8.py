"""Task 8: Recursive digit sum of the Student ID."""


def recursive_digit_sum(student_id):
    """Return the sum of digits in the student ID using recursion."""
    digits = [ch for ch in student_id if ch.isdigit()]
    if not digits:
        return 0
    if len(digits) == 1:
        return int(digits[0])
    return int(digits[0]) + recursive_digit_sum("".join(digits[1:]))


def main():
    student_id = input("Enter Student ID: ").strip()
    digit_sum = recursive_digit_sum(student_id)
    print(f"Recursive Digit Sum of Student ID: {digit_sum}")


if __name__ == "__main__":
    main()
