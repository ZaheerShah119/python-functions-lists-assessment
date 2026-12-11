
# Student Result Card Generator
# Assessment: Functions, Strings and Lists

SUBJECTS = ["English", "Mathematics", "Physics", "Chemistry", "Computer"]
PASSING_MARKS = 40


# Clean the student's name by removing extra spaces and capitalizing words.
def format_name(name):
    return name.strip().title()


# Get valid marks between 0 and 100 for a subject.
def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Invalid input! Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numeric marks.")


# Calculate percentage from obtained and maximum marks.
def calculate_percentage(total, max_total):
    return (total / max_total) * 100


# Return the grade according to the percentage.
def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


# Get a non-empty student name.
def get_student_name():
    while True:
        name = input("Enter student name: ")

        if name.strip():
            return format_name(name)

        print("Invalid input! Name cannot be empty.")


# Get a roll number containing digits only.
def get_roll_number():
    while True:
        roll_number = input("Enter roll number: ").strip()

        if roll_number.isdigit():
            return roll_number

        print("Invalid input! Roll number must contain digits only.")


# Collect marks for all five subjects.
def collect_subject_marks():
    marks_list = []

    for subject in SUBJECTS:
        marks = get_valid_marks(subject)
        marks_list.append(marks)

    return marks_list


# Display the student's complete result card.
def display_result_card(name, roll_number, marks_list, total, percentage, grade, result):
    print("\n" + "=" * 52)
    print("                 STUDENT RESULT CARD")
    print("=" * 52)

    print(f"Student Name : {name}")
    print(f"Roll Number  : {roll_number}")
    print("-" * 52)

    for subject, marks in zip(SUBJECTS, marks_list):
        print(f"{subject:<20}: {marks:>7.2f}")

    print("-" * 52)
    print(f"{'Total Marks':<20}: {total:>7.2f} / 500")
    print(f"{'Percentage':<20}: {percentage:>7.2f}%")
    print(f"{'Grade':<20}: {grade:>7}")
    print(f"{'Result':<20}: {result:>7}")

    print("=" * 52)


# Main program execution.
def main():
    print("=" * 52)
    print("          STUDENT RESULT CARD GENERATOR")
    print("=" * 52)

    student_name = get_student_name()
    roll_number = get_roll_number()
    marks_list = collect_subject_marks()

    total_marks = sum(marks_list)
    maximum_marks = len(SUBJECTS) * 100

    percentage = calculate_percentage(total_marks, maximum_marks)
    grade = get_grade(percentage)

    # A student must score at least 40 marks in every subject to pass.
    if all(marks >= PASSING_MARKS for marks in marks_list):
        result = "Pass"
    else:
        result = "Fail"

    display_result_card(
        student_name,
        roll_number,
        marks_list,
        total_marks,
        percentage,
        grade,
        result
    )


if __name__ == "__main__":
    main()
