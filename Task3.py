"""Task 3: Count character frequency in the full name."""


def count_character_frequency(name):
    """Return a dictionary counting each character, ignoring spaces and case."""
    frequency = {}
    for char in name.lower():
        if char == " ":
            continue
        frequency[char] = frequency.get(char, 0) + 1
    return frequency


def main():
    full_name = input("Enter Full Name: ").strip()
    frequency = count_character_frequency(full_name)

    print("Character Frequency:")
    for char, count in frequency.items():
        print(f"{char} : {count}")


if __name__ == "__main__":
    main()
