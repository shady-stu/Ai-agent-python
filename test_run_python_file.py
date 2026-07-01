from functions.run_python_file import run_python_file


def main():
    print("--- main.py without args ---")
    print(run_python_file("calculator", "main.py"))

    print("\n--- main.py with args ---")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\n--- tests.py ---")
    print(run_python_file("calculator", "tests.py"))

    print("\n--- ../main.py ---")
    print(run_python_file("calculator", "../main.py"))

    print("\n--- nonexistent.py ---")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\n--- lorem.txt ---")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    main()
