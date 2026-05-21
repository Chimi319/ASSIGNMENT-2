"""Task 1: Input and Validation for CSF101 personal pattern toolkit."""

def get_valid_number():
    """Prompt the user until a valid number between 3 and 9 is entered."""
    while True:
        value = input("Enter a number between 3 and 9: ").strip()
        if not value.isdigit():
            print("Invalid input. Please enter a number between 3 and 9.")
            continue

        number = int(value)
        if 3 <= number <= 9:
            return number

        print("Invalid input. Please enter a number between 3 and 9.")


def main():
    number = get_valid_number()
    print(f"Valid number entered: {number}")


if __name__ == "__main__":
    main()
