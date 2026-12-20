#Quatefya Bass
#CIS261
#WK10 VIBE Coding

from dataclasses import dataclass


FILE_NAME = "student_grades.txt"


@dataclass
class Student:
    name: str
    student_id: str
    test1: float
    test2: float
    test3: float

    @property
    def average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    @property
    def grade(self):
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"


def prompt_text(prompt):
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be blank.")
        elif "|" in value:
            print("The pipe character (|) is not allowed.")
        else:
            return value


def prompt_score(test_number):
    while True:
        try:
            score = float(input(f"Enter test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(students):
    print("\nAdd Student")
    name = prompt_text("Student name: ")
    student_id = prompt_text("Student ID: ")
    scores = [prompt_score(number) for number in range(1, 4)]
    students.append(Student(name, student_id, *scores))
    print(f"Record added for {name}.")


def display_students(students):
    if not students:
        print("\nNo student records to display.")
        return

    print(
        f"\n{'Name':<22} {'ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>5}"
    )
    print("-" * 80)
    for student in students:
        print(
            f"{student.name:<22.22} {student.student_id:<14.14} "
            f"{student.test1:>8.2f} {student.test2:>8.2f} "
            f"{student.test3:>8.2f} {student.average:>9.2f} "
            f"{student.grade:>5}"
        )


def display_statistics(students):
    if not students:
        print("\nNo student records available for statistics.")
        return

    averages = [student.average for student in students]
    print(f"\nHighest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_student(students):
    search_name = input("\nEnter the student name to search for: ").strip()
    matches = [
        student for student in students
        if student.name.casefold() == search_name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student found with the name '{search_name}'.")


def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student.name}|{student.student_id}|"
                    f"{student.test1:.2f}|{student.test2:.2f}|"
                    f"{student.test3:.2f}|{student.average:.2f}|"
                    f"{student.grade}\n"
                )
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False
    return True


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    name, student_id = fields[:2]
                    scores = [float(value) for value in fields[2:5]]
                    if not name or not student_id or any(
                        score < 0 or score > 100 for score in scores
                    ):
                        raise ValueError("Invalid student data")
                    students.append(Student(name, student_id, *scores))
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
    except FileNotFoundError:
        pass
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")
    return students


def main():
    students = load_students()
    print(f"Student Grade Calculator - loaded {len(students)} record(s).")

    while True:
        print(
            "\n1. Add student\n"
            "2. Display all students\n"
            "3. Display class statistics\n"
            "4. Search by name\n"
            "5. Save records\n"
            "Type ESC and press Enter to exit"
        )
        try:
            choice = input("Choose an option: ").strip()
        except EOFError:
            print("\nInput closed. Saving records before exit.")
            break

        if choice.casefold() in {"esc", "\x1b"}:
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            if save_students(students):
                print("Student records saved.")
        else:
            print("Invalid option. Choose 1-5 or type ESC to exit.")

    if save_students(students):
        print(f"Records saved to {FILE_NAME}. Goodbye.")


if __name__ == "__main__":
    main()