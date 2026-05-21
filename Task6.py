"""Task 6: Queue-based task simulation using a Python list."""


def process_keyword_queue(keyword):
    """Build and process queue tasks from each keyword character."""
    queue = []
    for char in keyword:
        queue.append(f"Analyse {char}")

    processed = []
    while queue:
        processed.append(queue.pop(0))

    return processed


def main():
    keyword = input("Enter Keyword: ").strip()
    print("Queue Processing:")
    for task in process_keyword_queue(keyword):
        print(f"Processing: {task}")


if __name__ == "__main__":
    main()
