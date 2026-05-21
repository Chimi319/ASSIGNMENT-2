"""Task 2: Generate a personal code from Student ID and keyword."""


def generate_personal_code(student_id, keyword):
    """Generate a personal code using the first and last letters of the keyword."""
    if not keyword:
        return f"-{student_id}-"
    return f"{keyword[0].upper()}-{student_id}-{keyword[-1].upper()}"


def main():
    student_id = input("Enter Student ID: ").strip()
    keyword = input("Enter Keyword: ").strip()
    personal_code = generate_personal_code(student_id, keyword)
    print(f"Personal Code: {personal_code}")


if __name__ == "__main__":
    main()
