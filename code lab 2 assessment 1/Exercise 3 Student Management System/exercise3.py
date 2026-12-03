import csv
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

#searches for text file
DATA_FILE = Path(__file__).resolve().parent / "studentMarks.txt"

#coursework marks are 20 each with the exam being out of 100
MAX_COURSEWORK_MARK = 20
MAX_EXAM_MARK = 100
MAX_TOTAL_MARK = (3 * MAX_COURSEWORK_MARK) + MAX_EXAM_MARK  # 160


def load_students(filename):
    #read and validate student records from the data file
    students = []

    with filename.open("r", newline="", encoding="utf-8-sig") as data_file:
        reader = csv.reader(data_file)

        # The first line contains the number of student records.
        #first line
        first_row = next(reader, None)
        if not first_row or len(first_row) != 1:
            raise ValueError("The first line must contain the student count.")

        try:
            expected_count = int(first_row[0].strip())
        except ValueError:
            raise ValueError("The student count must be an integer.")

        # Read each student's code, name, three coursework marks, and exam mark.
        for line_number, row in enumerate(reader, start=2):
            if not row or all(not value.strip() for value in row):
                continue

            if len(row) != 6:
                raise ValueError(
                    f"Line {line_number} must contain a code, name, "
                    "three coursework marks, and an exam mark."
                )

            student_code = row[0].strip()
            student_name = row[1].strip()

            if not student_code.isdigit() or not 1000 <= int(student_code) <= 9999:
                raise ValueError(f"Invalid student code on line {line_number}.")

            if not student_name:
                raise ValueError(f"Missing student name on line {line_number}.")

            try:
                coursework_marks = [int(value.strip()) for value in row[2:5]]
                exam_mark = int(row[5].strip())
            except ValueError:
                raise ValueError(f"Marks must be whole numbers (line {line_number}).")

            if any(
                mark < 0 or mark > MAX_COURSEWORK_MARK
                for mark in coursework_marks
            ):
                raise ValueError(
                    f"Coursework marks must be from 0 to "
                    f"{MAX_COURSEWORK_MARK} (line {line_number})."
                )

            if not 0 <= exam_mark <= MAX_EXAM_MARK:
                raise ValueError(
                    f"Exam marks must be from 0 to {MAX_EXAM_MARK} "
                    f"(line {line_number})."
                )

            students.append({
                "code": student_code,
                "name": student_name,
                "coursework": coursework_marks,
                "exam": exam_mark,
            })

    if len(students) != expected_count:
        raise ValueError(
            f"The file says there are {expected_count} students, "
            f"but {len(students)} records were found."
        )

    if not students:
        raise ValueError("No student records were found.")

    return students


def get_results(student):
#calculates the coursework marks, percentages, grade and total
    coursework_total = sum(student["coursework"])
    total_score = coursework_total + student["exam"]
    percentage = (total_score / MAX_TOTAL_MARK) * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return coursework_total, total_score, percentage, grade


def format_student(student):
    #format one student's results for display
    coursework_total, total_score, percentage, grade = get_results(student)

    return (
        f"Student name: {student['name']}\n"
        f"Student number: {student['code']}\n"
        f"Total coursework mark: {coursework_total} / 60\n"
        f"Exam mark: {student['exam']} / 100\n"
        f"Overall mark: {total_score} / {MAX_TOTAL_MARK}\n"
        f"Overall percentage: {percentage:.2f}%\n"
        f"Grade: {grade}\n"
        f"{'-' * 48}\n"
    )


def display_report(text):
    #replace the output area with the supplied report
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, text)
    output_box.config(state="disabled")


def view_all_students():
    #show every student and the class average percentage
    report = "".join(format_student(student) for student in students)

    average_percentage = sum(
        get_results(student)[2] for student in students
    ) / len(students)

    report += (
        f"\nNumber of students: {len(students)}\n"
        f"Class average percentage: {average_percentage:.2f}%\n"
    )
    display_report(report)


def view_individual_student():
    #find a student by student code or full name
    search_value = search_entry.get().strip()

    if not search_value:
        messagebox.showinfo("Search", "Enter a student name or number.")
        return

    matches = [
        student for student in students
        if (
            student["code"] == search_value
            or student["name"].casefold() == search_value.casefold()
        )
    ]

    if matches:
        display_report("".join(format_student(student) for student in matches))
    else:
        display_report("No student found. Check the name or student number.")


def view_highest_student():
    #show the student with the highest overall score.
    student = max(students, key=lambda item: get_results(item)[1])
    display_report(
        "Student with the highest overall score\n\n"
        + format_student(student)
    )


def view_lowest_student():
    #show the student with the lowest overall score
    student = min(students, key=lambda item: get_results(item)[1])
    display_report(
        "Student with the lowest overall score\n\n"
        + format_student(student)
    )


#loads the data and if an error occurs it just blows up
try:
    students = load_students(DATA_FILE)
except (OSError, ValueError) as error:
    error_root = tk.Tk()
    error_root.withdraw()
    messagebox.showerror(
        "Unable to load student data",
        f"{error}\n\nCheck that the file exists here:\n{DATA_FILE}",
    )
    error_root.destroy()
    raise SystemExit(1)


#windowssssss
root = tk.Tk()
root.title("Student Management System")
root.geometry("760x620")

ttk.Label(
    root,
    text="Student Management System",
    font=("Roboto", 18, "bold"),
).pack(pady=(12, 8))

#searching tool for the system
search_frame = ttk.Frame(root)
search_frame.pack(fill="x", padx=12, pady=6)

ttk.Label(search_frame, text="Student name or number:").pack(side="left")

search_entry = ttk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=8)
search_entry.bind("<Return>", lambda _event: view_individual_student())

#buttons for each menu
button_frame = ttk.Frame(root)
button_frame.pack(fill="x", padx=12, pady=6)

ttk.Button(
    button_frame,
    text="1. View all records",
    command=view_all_students,
).pack(side="left", padx=4)

ttk.Button(
    button_frame,
    text="2. View individual",
    command=view_individual_student,
).pack(side="left", padx=4)

ttk.Button(
    button_frame,
    text="3. Highest score",
    command=view_highest_student,
).pack(side="left", padx=4)

ttk.Button(
    button_frame,
    text="4. Lowest score",
    command=view_lowest_student,
).pack(side="left", padx=4)

#making it scrollable 
output_frame = ttk.Frame(root)
output_frame.pack(fill="both", expand=True, padx=12, pady=10)

scrollbar = ttk.Scrollbar(output_frame)
scrollbar.pack(side="right", fill="y")

output_box = tk.Text(
    output_frame,
    wrap="word",
    font=("Roboto", 10),
    yscrollcommand=scrollbar.set,
)
output_box.pack(side="left", fill="both", expand=True)
output_box.config(state="disabled")

root.mainloop()

#references and links
#this entire playlist https://youtube.com/playlist?list=PL105eZx4YyKzHf0QPaHPuOWfe2MxX8bhn&si=1IKM8vM-xubHtJQi
#ok this one actually sucked aswell
#lots of working to do with a database/dictionary
#otherwise by defining a few commands and using lambda i was able to display highest/lowest grades