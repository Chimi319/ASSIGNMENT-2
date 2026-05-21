"""Task 7: Generate a number triangle using loops."""


def print_number_pattern(number):
    """Print a triangle of numbers from 1 up to the given number."""
    print("Number Pattern:")
    for i in range(1, number + 1):
        print(" ".join(str(x) for x in range(1, i + 1)))


def main():
    while True:
        value = input("Enter a number between 3 and 9: ").strip()
        if value.isdigit():
            number = int(value)
            if 3 <= number <= 9:
                break
        print("Invalid input. Please enter a number between 3 and 9.")

    print_number_pattern(number)


if __name__ == "__main__":
    main()
