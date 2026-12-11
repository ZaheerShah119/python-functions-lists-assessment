
# Python Functions, Strings and Lists Assessment

## 1. Project Overview

This project is developed as part of the Python Functions, Strings and Lists Assessment.

It consists of two independent Python programs that demonstrate the practical application of functions, strings, lists, loops, conditional statements, input validation, and built-in functions.

Both programs are designed according to the assessment requirements, with a focus on code readability, proper validation, modular programming, and accurate results.

## 2. Project Structure

```text
python-functions-lists-assessment/
│
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

## 3. Task 1: Student Result Card Generator

The Student Result Card Generator collects a student's name, roll number, and marks in five subjects. It validates the information, calculates the total marks and percentage, determines the grade, and generates a formatted result card.

### Features

- Accepts student name and roll number.
- Removes unnecessary spaces and formats names using `strip()` and `title()`.
- Validates roll numbers using `isdigit()`.
- Collects marks in five subjects.
- Validates marks within the range of 0 to 100.
- Calculates total marks and percentage.
- Assigns grades according to the specified grading criteria.
- Declares the result as Fail if any subject has marks below 40.
- Displays a properly formatted result card using f-strings.

### Required Functions

| Function | Purpose |
|---|---|
| `get_valid_marks(subject)` | Gets and validates subject marks |
| `calculate_percentage(total, max_total)` | Calculates percentage |
| `get_grade(percentage)` | Determines the grade |
| `format_name(name)` | Formats the student's name |

Additional functions are used to organize input handling, data collection, and result display.

### Grading Criteria

| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | Fail |

**Passing Condition:** A student must score at least 40 marks in every subject to receive a Pass result, regardless of the overall percentage.

## 4. Task 2: Class Marks Analyzer

The Class Marks Analyzer collects student names and marks, stores them in separate lists, and performs an analysis of the overall class performance.

### Features

- Accepts the number of students.
- Stores student names and marks in separate lists.
- Uses `append()` to add student information.
- Validates marks between 0 and 100.
- Calculates the class average.
- Identifies the highest and lowest marks along with student names.
- Counts passed and failed students.
- Displays students who scored above the class average.
- Sorts marks from highest to lowest.

### Python List Operations

| Operation | Purpose |
|---|---|
| `append()` | Adds names and marks to lists |
| `len()` | Counts the number of students |
| `sum()` | Calculates the total marks |
| `max()` | Finds the highest marks |
| `min()` | Finds the lowest marks |
| `sorted()` | Sorts marks in descending order |

Additional functions are used for collecting student data, calculating statistics, and displaying analysis.

## 5. Python Concepts Used

| Concept | Application |
|---|---|
| Functions | Dividing programs into reusable tasks |
| Parameters | Passing information to functions |
| Return Values | Returning collected and calculated data |
| Strings | Processing student names and roll numbers |
| `strip()` | Removing unnecessary spaces |
| `title()` | Formatting student names |
| `isdigit()` | Validating roll numbers |
| Lists | Storing student names and marks |
| `append()` | Adding elements to lists |
| Loops | Repeating input and processing |
| Conditional Statements | Applying validation and grading rules |
| `try-except` | Handling invalid numeric input |
| F-Strings | Formatting output |
| Built-in Functions | Performing calculations and analysis |

## 6. Requirements

- Python 3.8 or later
- Visual Studio Code or another Python editor
- Command Prompt or terminal

No external libraries are required.

## 7. How to Run the Programs

Clone or download the project repository and open its folder in a terminal.

### Run Task 1

```bash
python result_card_generator.py
```

### Run Task 2

```bash
python class_marks_analyzer.py
```

Both programs run independently.

## 8. Sample Input and Output

### Task 1: Student Result Card Generator

**Sample Input**

```text
Student Name: Ali Khan
Roll Number: 101
English: 95
Mathematics: 92
Physics: 88
Chemistry: 90
Computer: 95
```

**Expected Output**

```text
STUDENT RESULT CARD

Student Name : Ali Khan
Roll Number  : 101

English             : 95.00
Mathematics         : 92.00
Physics             : 88.00
Chemistry           : 90.00
Computer            : 95.00

Total Marks  : 460.00 / 500
Percentage   : 92.00%
Grade        : A+
Result       : Pass
```

### Task 2: Class Marks Analyzer

**Sample Input**

```text
Number of students: 5

Ali: 90
Ahmed: 75
Sara: 40
Hassan: 95
Ayesha: 50
```

**Expected Analysis**

```text
Total Students : 5
Class Average  : 70.00

Highest Marks:
Hassan: 95.00

Lowest Marks:
Sara: 40.00

Passed Students : 4
Failed Students : 1

Students Above Class Average:
Ali: 90.00
Ahmed: 75.00
Hassan: 95.00

Marks Sorted:
95.00
90.00
75.00
50.00
40.00
```

## 9. Test Cases

The following test cases cover valid inputs, invalid inputs, boundary values, and important program conditions.

### Task 1: Student Result Card Generator

| No. | Test Scenario | Expected Result |
|---|---|---|
| 1 | Valid student information | Result card is displayed |
| 2 | Name contains extra spaces | Name is properly formatted |
| 3 | Empty student name | Name is requested again |
| 4 | Roll number contains letters | Roll number is rejected |
| 5 | Marks contain non-numeric input | Marks are requested again |
| 6 | Marks are below 0 | Marks are rejected |
| 7 | Marks are above 100 | Marks are rejected |
| 8 | Percentage is 90 or above | Grade A+ |
| 9 | Percentage is exactly 80 | Grade A |
| 10 | Any subject has marks below 40 | Final result is Fail |

### Task 2: Class Marks Analyzer

| No. | Test Scenario | Expected Result |
|---|---|---|
| 1 | Valid student information | Class analysis is displayed |
| 2 | Number of students is 0 | Input is requested again |
| 3 | Number of students is negative | Input is requested again |
| 4 | Number of students is non-numeric | Input is requested again |
| 5 | Empty student name | Name is requested again |
| 6 | Marks are below 0 | Marks are rejected |
| 7 | Marks are above 100 | Marks are rejected |
| 8 | Marks contain non-numeric input | Marks are requested again |
| 9 | Marks are exactly 50 | Student is counted as Pass |
| 10 | Multiple students have the same highest marks | All highest-scoring students are displayed |

**Testing Note:** These are defined test scenarios and expected results. Actual test execution should be performed before submission.

## 10. Input Validation and Error Handling

Both programs include input validation to ensure that invalid information is not processed.

- Student names cannot be empty.
- Roll numbers must contain digits only.
- Subject marks must be between 0 and 100.
- Invalid numeric input is handled using `try-except`.
- The Class Marks Analyzer requires a positive number of students.
- Invalid entries are requested again instead of terminating the program.

## 11. Learning Outcomes

This assessment provides practical experience in:

- Defining and calling Python functions.
- Using parameters and return values.
- Processing strings with built-in methods.
- Creating and managing lists.
- Applying loops and conditional statements.
- Validating user input.
- Using Python built-in functions.
- Writing organized, readable, and reusable code.

## 12. Author Information

**GitHub Username:** ZaheerShah119

**Email:** syedzaheershah2026@gmail.com

## 13. Conclusion

This project demonstrates the practical use of Python functions, strings, and lists through two independent student-related programs.

It focuses on modular programming, input validation, logical problem-solving, and accurate data processing while following the requirements of the assessment.
