# Week 3 Python Assignment

## Overview
This project demonstrates core Python concepts including:

- Sorting and searching algorithms
- Regular expressions
- Custom modules
- Virtual environments and packaging
- Basic documentation

The application is menu-driven and allows the user to choose which task to execute from a single entry point.

---

## Folder Structure

Week3_Assignment_Name/
├── main.py
├── utils.py
├── regex_extractor.py
├── sample.txt
├── requirements.txt
└── README.md

---

## main.py (Main Program)
- Acts as the single entry point of the project
- Displays a menu to the user:
  1. Sorting & Searching
  2. Regex Extraction
- Calls the appropriate functions based on user input
- Imports functions from `utils.py` and `regex_extractor.py`

This file controls the program flow and user interaction.

---

## utils.py (Custom Module)
This file contains helper functions related to sorting and searching.

### bubble_sort(numbers)
- Implements Bubble Sort without using built-in sort functions
- Compares adjacent elements and swaps them if needed
- Returns a new sorted list

### binary_search(numbers, target)
- Implements Binary Search without using built-in search functions
- Works only on a sorted list
- Returns the index of the target if found, otherwise returns -1

These functions are imported and used in `main.py`.

---

## regex_extractor.py (Regex Script)
- Reads text data from `sample.txt`
- Uses the built-in `re` module only
- Extracts and prints:
  - Email addresses
  - Phone numbers
  - Dates
- All regex logic is implemented inside a function so it can be reused from `main.py`

---

## sample.txt
- Contains sample data for testing regex extraction
- Includes email addresses, phone numbers, and dates in text format

---

## Task 4: Virtual Environment & Packaging
Steps followed:

1. Create virtual environment:
   python -m venv venv

2. Activate virtual environment (Windows):
   venv\Scripts\activate

3. Install a package:
   pip install boto3

4. Generate requirements file:
   pip freeze > requirements.txt

---

## Task 5: How to Run the Project

Run the following command:

python main.py

Follow the on-screen menu to choose the required task.

---

## Notes
- No built-in sorting or searching functions were used
- Code is properly formatted and modular
- Project meets all assignment requirements
