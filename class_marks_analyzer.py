
# Class Marks Analyzer
# Assessment: Functions, Strings and Lists


# Get a valid positive number of students.
def get_student_count():
    while True:
        try:
            count = int(input("Enter number of students: "))

            if count > 0:
                return count

            print("Invalid input! Number of students must be greater than 0.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")


# Get a non-empty student name.
def get_student_name():
    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name.title()

        print("Invalid input! Student name cannot be empty.")


# Get valid marks between 0 and 100.
def get_student_marks(name):
    while True:
        try:
            marks = float(input(f"Enter marks for {name} (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Invalid input! Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numeric marks.")


# Collect student names and marks in separate lists.
def collect_student_data():
    names = []
    marks_list = []

    student_count = get_student_count()

    for number in range(1, student_count + 1):
        print(f"\nStudent {number}")

        name = get_student_name()
        marks = get_student_marks(name)

        names.append(name)
        marks_list.append(marks)

    return names, marks_list


# Calculate and return class performance statistics.
def calculate_statistics(marks_list):
    average = sum(marks_list) / len(marks_list)
    highest = max(marks_list)
    lowest = min(marks_list)

    pass_count = 0
    fail_count = 0

    for marks in marks_list:
        if marks >= 50:
            pass_count += 1
        else:
            fail_count += 1

    return average, highest, lowest, pass_count, fail_count


# Display students who scored above the class average.
def display_above_average(names, marks_list, average):
    print("\nSTUDENTS ABOVE CLASS AVERAGE")
    print("-" * 40)

    found = False

    for name, marks in zip(names, marks_list):
        if marks > average:
            print(f"{name:<20} {marks:.2f}")
            found = True

    if not found:
        print("No student scored above the class average.")


# Display the complete class analysis.
def display_analysis(names, marks_list):
    average, highest, lowest, pass_count, fail_count = (
        calculate_statistics(marks_list)
    )

    print("\n" + "=" * 50)
    print("               CLASS MARKS ANALYSIS")
    print("=" * 50)

    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {average:.2f}")

    print("\nHIGHEST MARKS")
    print("-" * 50)

    for name, marks in zip(names, marks_list):
        if marks == highest:
            print(f"{name}: {marks:.2f}")

    print("\nLOWEST MARKS")
    print("-" * 50)

    for name, marks in zip(names, marks_list):
        if marks == lowest:
            print(f"{name}: {marks:.2f}")

    print("\nCLASS RESULT")
    print("-" * 50)
    print(f"Passed Students : {pass_count}")
    print(f"Failed Students : {fail_count}")

    display_above_average(names, marks_list, average)

    sorted_marks = sorted(marks_list, reverse=True)

    print("\nMARKS SORTED (HIGHEST TO LOWEST)")
    print("-" * 50)

    for marks in sorted_marks:
        print(f"{marks:.2f}")

    print("=" * 50)


# Run the class marks analyzer.
def main():
    print("=" * 50)
    print("                CLASS MARKS ANALYZER")
    print("=" * 50)

    names, marks_list = collect_student_data()
    display_analysis(names, marks_list)


if __name__ == "__main__":
    main()
