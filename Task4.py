"""Task 4: Display unique vowels and consonants from full name and keyword."""


def find_unique_vowels_consonants(text):
    """Return sorted unique vowels and consonants from the given text."""
    vowels = set("aeiou")
    unique_vowels = set()
    unique_consonants = set()

    for char in text.lower():
        if not char.isalpha():
            continue
        if char in vowels:
            unique_vowels.add(char)
        else:
            unique_consonants.add(char)

    return sorted(unique_vowels), sorted(unique_consonants)


def main():
    full_name = input("Enter Full Name: ").strip()
    keyword = input("Enter Keyword: ").strip()
    vowels, consonants = find_unique_vowels_consonants(full_name + keyword)

    print("Unique Vowels: " + ", ".join(vowels) if vowels else "Unique Vowels:")
    print("Unique Consonants: " + ", ".join(consonants) if consonants else "Unique Consonants:")


if __name__ == "__main__":
    main()
