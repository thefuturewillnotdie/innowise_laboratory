"""
The Student Grade Analyzer is a command-line Python application that
allows users to manage student records and their grades. The program
supports adding students, entering grades, generating performance
reports, and identifying top performers.
The program runs in a loop, showing the menu, receiving user input, and
executing the corresponding function until the user chooses to exit.
"""

from statistics import mean
from typing import TypedDict, Callable, TypeAlias, cast


# Define a TypedDict for student records
class Student(TypedDict):
    name: str
    grades: list[int]


# Define the return type of all_averages()
StudentAverage: TypeAlias = tuple[str, float | None]


# Define a type for MENU
MenuFunction = Callable[[list[Student]], str | None]


class MenuItem(TypedDict):
    description: str
    function: MenuFunction


# Define helper functions
def get_menu_option(app_menu: dict[str, MenuItem]) -> str:
    """
    Displays a student grade analyzer menu and captures the user's menu
    option choice. It prints the menu options provided in the ``menu``
    dictionary and continuously prompts the user for input until a valid
    choice is made.

    Args:
        app_menu (dict): Dictionary of menu options where keys are
                         integers representing menu item numbers
                         and values are the corresponding descriptions.
    Returns:
        str: The user's menu option choice.
    """
    print("\n--- Student Grade Analyzer ---")
    for key, value in app_menu.items():
        print(f"{key}. {value['description']}")
    while True:
        user_choice = input("Enter your choice: ").strip()
        if user_choice not in app_menu:
            print("Please select one of the menu options (1-5).")
        else:
            return user_choice


def get_student_name() -> str:
    """
    Gets a valid student name input from the user.

    This function prompts the user repeatedly until a valid student name
    is entered. A valid student name must not be empty and can only
    contain alphabetic characters, spaces, hyphens, or apostrophes.
    The function then returns the name in a title-cased format.

    Returns:
        str: A string representing the validated, title-cased student
            name.
    """
    while True:
        student_name = input("Enter student name: ").strip()
        student_name = " ".join(student_name.split())
        if not student_name:
            print(
                "The name cannot be empty. "
                "Please enter a valid student name."
            )
            continue
        if all(
            char.isalpha() or char in " -'" for char in student_name
        ):
            return student_name.title()
        print(
            "Only letters, spaces, hyphens, "
            "and apostrophes are allowed. Please try again."
        )


def is_name_in_list(
    data: list[Student], student_name: str
) -> int | None:
    """
    Check whether a student's name already exists in the list.

    Args:
        data (list): The list of student dictionaries.
        student_name (str): The name to search for.

    Returns:
        int | bool: The index of the student if found, otherwise None.
    """
    for index, student in enumerate(data):
        if student["name"] == student_name:
            return index
    return None


def is_any_grade(data: list[Student]) -> bool:
    """
    Check if someone of the students has at least one grade.

    Args:
        data (list): The list of student dictionaries.

    Returns:
        bool: True if at least one grade exists, False otherwise.
    """
    return any(student["grades"] for student in data)


def student_average(student: Student) -> float | None:
    """
    Calculate the student's average grade if grades exist.

    Arg:
        student (dict): The dictionary with keys "name" and "grades".

    Returns:
        float | None: The student's average rounded to one decimal
                        place, or None if the student has no grades.
    """
    return (
        round(mean(student["grades"]), 1) if student["grades"] else None
    )


def all_averages(data: list[Student]) -> list[StudentAverage]:
    """
    Creates a list of all students with their average grade.
    If grades are absent, adds None.

    Args:
        data (list): The list of student dictionaries.

    Returns:
        list[SudentAverage]: The list of (name, average) pairs.
    """
    return [
        (student["name"], student_average(student))
        for student in data
        ]


def filter_not_empty(
    averages: list[StudentAverage]) -> list[tuple[str, float]]:
    """
    Return a list of (name, average) pairs where the average value is 
    not None, making the resulting list safe for calling max() 
    with a key.

    Agrs:
        averages (list): A list of student name and average pairs; 
                         the average may be a float or None.

    Returns:
        list[tuple[str, float]]: A new list containing only the pairs 
                                 where the average is float.
    """
    return [
        (name, cast(float, average))
        for name, average in averages
        if average is not None
    ]


# Define main menu functions
def add_student_name(data: list[Student]) -> None:
    """
    Adds a new student name to the provided list if it does not already
    exist.

    The function retrieves a student name and checks whether it already
    exists in the provided list. If the name is not found, it creates
    a new entry for the student, including an empty list for grades,
    and appends it to the list.

    If the name exists, an appropriate message is printed.

    Args:
        data (list): A list of student dictionaries, each containing
                     information such as name and grades.
    """
    student_name = get_student_name()

    if is_name_in_list(data, student_name) is None:
        data.append({"name": student_name, "grades": []})
    else:
        print(f"\nThe student named {student_name} exists already.")


def add_student_grades(data: list[Student]) -> None:
    """
    Prompt the user to enter grades for an existing student.
    Validation:
    - the entered value is integer within the range of 0 to 100
        (including),
    - empty input is not allowed,
    - adds grades to an existing student record only.

    Displays error messages for invalid inputs.

    Args:
        data (list): The list of student dictionaries.
    """
    student_grades: list[int] = []
    student_name = get_student_name()
    index = is_name_in_list(data, student_name)
    if index is None:
        print(f"\nThe student named {student_name} is not found.")
    else:
        # Get student grades
        while True:
            grade_str = input("Enter a grade (or 'done' to finish): ")
            if grade_str.lower() == "done":
                data[index]["grades"].extend(student_grades)
                break
            else:
                try:
                    grade_int = int(grade_str)
                except ValueError:
                    print(
                        "Invalid input. Please enter an integer number "
                        "between 0 and 100 (including)."
                    )
                    continue
                if not 0 <= grade_int <= 100:
                    print(
                        "Invalid input. Please enter an integer "
                        "number between 0 and 100 (including)."
                    )
                else:
                    student_grades.append(grade_int)


def show_report(data: list[Student]) -> None:
    """
    Display a report of all students and their average grades.
    Separately display maximal and minimal average grades among
    students, overall average grades.

    Args:
        data (list): The list of student dictionaries.
    """
    print("\n--- Student Report ---")
    # Check if there are any students and grades
    if not bool(data):
        print("There are no students in the list.")
    elif not is_any_grade(data):
        print("None of the students has any grade yet.")
    else:
        # Calculate averages and display the report
        names_averages = all_averages(data)
        only_averages: list[float] = []
        for name, average in names_averages:
            if average is not None:
                only_averages.append(average)
                print(f"{name}'s average grade is {average}.")
            else:
                print(f"{name}'s average grade is N/A.")
        print("-" * 25)
        print(f"Max Average: {max(only_averages)}")
        print(f"Min Average: {min(only_averages)}")
        print(f"Overall Average: {round(mean(only_averages), 1)}")


def find_top_performer(data: list[Student]) -> None:
    """
    Identifies and displays the top-performing student(s) based on
    their grade averages from the provided data. The function analyzes
    the data input to determine if it contains any students and grades.
    If grades are present, it calculates the averages and determines
    the highest-performing student(s). If multiple students share the
    highest average, all such students are displayed.

    Args:
        data (list): A list of student records
    """
    # Check if there are any students and grades
    if not bool(data):
        print("\nThere are no students in the list.")
    elif not is_any_grade(data):
        print("\nNone of the students has any grades yet.")
    # Calculate averages and identify top performer(s)
    else:
        names_averages = all_averages(data)

        not_empty_data = filter_not_empty(names_averages)

        max_average_student = max(
            not_empty_data, key=lambda x: x[1]
        )
        max_average: float = max_average_student[1]

        top_students: list[str] = [
            name
            for name, average in not_empty_data
            if average == max_average
        ]

        if len(top_students) > 1:
            print(
                f"\n{', '.join(top_students)} have "
                f"the highest average of {max_average}."
            )
        else:
            print(
                f"\nThe student with the highest average is "
                f"{top_students[0]} with a grade of {max_average}."
            )


def exiting(_data=None) -> str:
    """
    Print a message indicating the program is exiting.

    Returns:
        str: "EXIT"
    """
    print("\nExiting Program.")
    return "EXIT"


# Define the menu options
MENU: dict[str, MenuItem] = {
    "1": {
        "description": "Add a new student",
        "function": add_student_name,
    },
    "2": {
        "description": "Add a grades for a student",
        "function": add_student_grades,
    },
    "3": {
        "description": "Show report (all students)",
        "function": show_report,
    },
    "4": {
        "description": "Find top performer",
        "function": find_top_performer,
    },
    "5": {
        "description": "Exit", 
        "function": exiting},
}


def main() -> None:
    """Main program loop."""
    # Stores the students as dictionaries inside a list
    students: list[Student] = []

    while True:
        choice = get_menu_option(MENU)
        result = MENU[choice]["function"](students)
        if result == "EXIT":
            break


if __name__ == "__main__":
    main()
