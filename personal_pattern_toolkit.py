"""Personal Pattern Toolkit for CSF101 assignment.
This program demonstrates input handling, string processing, dictionary usage,
stack and queue operations, loops, and recursion.
"""


def get_valid_number():
    """Prompt until the user enters an integer between 3 and 9."""
    while True:
        value = input("Enter a number between 3 and 9: ").strip()
        if not value.isdigit():
            print("Invalid input. Please enter a number between 3 and 9.")
            continue

        number = int(value)
        if 3 <= number <= 9:
            return number

        print("Invalid input. Please enter a number between 3 and 9.")


def generate_personal_code(student_id, keyword):
    """Generate the personal code from keyword and student ID."""
    if not keyword:
        return f"-{student_id}-"
    return f"{keyword[0].upper()}-{student_id}-{keyword[-1].upper()}"


def count_character_frequency(name):
    """Count each character in the name, ignoring spaces and case."""
    frequency = {}
    for char in name.lower():
        if char == " ":
            continue
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


def find_unique_vowels_consonants(text):
    """Return sorted unique vowels and consonants from input text."""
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


def check_balanced_brackets(expression):
    """Check if the bracket expression is balanced using a stack."""
    stack = []
    matching = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in matching.values():
            stack.append(char)
        elif char in matching:
            if not stack or stack.pop() != matching[char]:
                return False

    return len(stack) == 0


def process_keyword_queue(keyword):
    """Simulate a queue of tasks using a Python list."""
    queue = []
    for char in keyword:
        queue.append(f"Analyse {char}")

    processed = []
    while queue:
        processed.append(queue.pop(0))

    return processed


def print_number_pattern(number):
    """Print a number triangle from 1 up to the given number."""
    for i in range(1, number + 1):
        print(" ".join(str(x) for x in range(1, i + 1)))


def recursive_digit_sum(student_id):
    """Recursively calculate the sum of digits in the student ID."""
    digits = [ch for ch in student_id if ch.isdigit()]
    if not digits:
        return 0
    if len(digits) == 1:
        return int(digits[0])
    return int(digits[0]) + recursive_digit_sum("".join(digits[1:]))


def display_summary(student_id, full_name, keyword, number, bracket_expression):
    """Display a program summary including inputs and complexity analysis."""
    print("\n===== Summary =====")
    print("My Unique Input:")
    print(f"Student ID: {student_id}")
    print(f"Full Name: {full_name}")
    print(f"Keyword: {keyword}")
    print(f"Number: {number}")
    print(f"Bracket Expression: {bracket_expression}")

    print("\nComplexity Analysis:")
    print("Character frequency: O(n) time, O(n) space")
    print("Unique vowels and consonants: O(n) time, O(n) space")
    print("Bracket checking: O(n) time, O(n) space")
    print("Queue processing: O(n^2) time due to pop(0) on a list, O(n) space")
    print("Number pattern printing: O(k^2) time, O(1) additional space")
    print("Recursive digit sum: O(d) time, O(d) recursion space")


def main():
    print("===== Personal Pattern Toolkit =====")
    student_id = input("Enter Student ID: ").strip()
    full_name = input("Enter Full Name: ").strip()
    keyword = input("Enter Keyword: ").strip()
    number = get_valid_number()
    bracket_expression = input("Enter bracket expression: ").strip()

    personal_code = generate_personal_code(student_id, keyword)
    print(f"Personal Code: {personal_code}")

    frequency = count_character_frequency(full_name)
    print("Character Frequency:")
    for char, count in frequency.items():
        print(f"{char} : {count}")

    vowels, consonants = find_unique_vowels_consonants(full_name + keyword)
    print("Unique Vowels: " + ", ".join(vowels) if vowels else "Unique Vowels:")
    print("Unique Consonants: " + ", ".join(consonants) if consonants else "Unique Consonants:")

    balanced = check_balanced_brackets(bracket_expression)
    print(f"Balanced Brackets: {'Yes' if balanced else 'No'}")

    print("Queue Processing:")
    for task in process_keyword_queue(keyword):
        print(f"Processing: {task}")

    print("Number Pattern:")
    print_number_pattern(number)

    digit_sum = recursive_digit_sum(student_id)
    print(f"Recursive Digit Sum of Student ID: {digit_sum}")

    display_summary(student_id, full_name, keyword, number, bracket_expression)


if __name__ == "__main__":
    main()
