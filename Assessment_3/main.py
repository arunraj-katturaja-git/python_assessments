from utils import bubble_sort, binary_search
from regex_extractor import extract_patterns


def sorting_searching():
    """
    This function handles sorting and searching operations.
    It allows the user to sort a list or search for a number.
    """
    numbers = [45, 12, 89, 34, 2, 7, 19]

    # Display the original list
    print("\nOriginal List:", numbers)
    print("1. Sort the list")
    print("2. Search a number")

    # Ask the user to choose an option
    choice = input("Enter your choice (1 or 2): ").strip()

    # Option 1: Sort the list using Bubble Sort
    if choice == "1":
        sorted_numbers = bubble_sort(numbers)
        print("Sorted List:", sorted_numbers)

    # Option 2: Search for a number using Binary Search
    elif choice == "2":
        # Binary Search requires a sorted list
        sorted_numbers = bubble_sort(numbers)

        # Get the number to search from the user
        target = int(input("Enter number to search: "))

        index = binary_search(sorted_numbers, target)

        if index != -1:
            print(f"{target} found at index {index}")
        else:
            print(f"{target} not found in the list")

    # Handle invalid input
    else:
        print("Invalid choice.")


def main():
    """
    This is the main function.
    It asks the user which program they want to run.
    """
    print("Choose which program to run:")
    print("1. Sorting & Searching")
    print("2. Regex Extraction")

    # Get the user's choice
    option = input("Enter your choice (1 or 2): ").strip()

    # Run sorting and searching program
    if option == "1":
        sorting_searching()

    # Run regex extraction program
    elif option == "2":
        extract_patterns("sample.txt")

    # Handle invalid input
    else:
        print("Invalid option.")


# Program starts execution from here
if __name__ == "__main__":
    main()
