
# ============================================================
#                     ANSH ACADEMY
#              STUDENT ADMISSION MANAGEMENT SYSTEM
#
#                 Developed by Ansh Kumar Pandey
#                         Version 1.0
# ============================================================

import os
import json
import re
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.align import Align
from rich.columns import Columns

# ------------------------------------------------------------
# CONFIGURATION
# ------------------------------------------------------------

console = Console()
DATA_FILE = "ansh_academy_data.json"

students = []
subjects = {
    "English",
    "Mathematics",
    "Science",
    "Computer Science"
}

adm_counter = 1

# ------------------------------------------------------------
# SAVE DATA
# ------------------------------------------------------------

def save_data():
    data = {
        "students": students,
        "subjects": sorted(subjects),
        "adm_counter": adm_counter
    }

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# ------------------------------------------------------------
# LOAD DATA
# ------------------------------------------------------------

def load_data():
    global students, subjects, adm_counter

    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        students = [tuple(s) for s in data.get("students", [])]
        subjects = set(data.get("subjects", []))
        adm_counter = int(data.get("adm_counter", 1))

    except (json.JSONDecodeError, OSError, ValueError, TypeError):
        console.print(
            "[bold red]Unable to read data file. "
            "Please check your data file.[/bold red]"
        )
        raise SystemExit(1)


# ------------------------------------------------------------
# DESIGN COMPONENTS
# ------------------------------------------------------------

def clear_screen():
    console.clear()


def separator():
    console.print("[gold1]" + "━" * 65 + "[/gold1]")


def show_header():
    clear_screen()

    title = Text()
    title.append("ANSH ", style="bold white")
    title.append("ACADEMY", style="bold gold1")
    title.append("\nSTUDENT ADMISSION MANAGEMENT SYSTEM",
                 style="dim white")

    console.print(
        Panel(
            Align.center(title),
            border_style="gold1",
            box=box.DOUBLE,
            padding=(1, 2)
        )
    )

    console.print(
        Align.center(
            "[dim]Designed & Developed by Ansh Kumar Pandey[/dim]"
        )
    )
    console.print()


def success(text):
    console.print(f"\n[bold green]✔ {text}[/bold green]")


def error(text):
    console.print(f"\n[bold red]✘ {text}[/bold red]")


def pause():
    console.input("\n[dim]Press ENTER to continue...[/dim]")


# ------------------------------------------------------------
# INPUT VALIDATION
# ------------------------------------------------------------

def get_required(prompt):
    while True:
        value = console.input(f"[gold1]{prompt}[/gold1]").strip()

        if value:
            return value

        error("This field is mandatory. Please enter a value.")


def get_phone():
    while True:
        phone = get_required("Parent phone number: ")

        if re.fullmatch(r"[6-9][0-9]{9}", phone):
            return phone

        error("Enter a valid 10-digit Indian mobile number.")


def get_email():
    while True:
        email = get_required("Parent email address: ")

        if re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            email
        ):
            return email

        error("Enter a valid email address.")


def get_age():
    while True:
        age = get_required("Student age: ")

        if age.isdigit() and 3 <= int(age) <= 100:
            return int(age)

        error("Enter a valid age between 3 and 100.")


def get_class():
    while True:
        value = get_required("Admission class: ")

        if re.fullmatch(r"(Nursery|LKG|UKG|[1-9]|1[0-2])",
                        value, re.IGNORECASE):
            return value.upper() if value.isalpha() else value

        error("Enter Nursery, LKG, UKG or a class from 1 to 12.")


# ------------------------------------------------------------
# AUTOMATIC ADMISSION NUMBER
# ------------------------------------------------------------

def generate_admno():
    global adm_counter

    admno = f"ADM{adm_counter:04d}"
    adm_counter += 1

    return admno


# ------------------------------------------------------------
# ADMISSION RECEIPT
# ------------------------------------------------------------

def show_receipt(student):

    labels = [
        "Admission Number",
        "Student Name",
        "Father Name",
        "Age",
        "Parent Phone",
        "Parent Email",
        "Address",
        "Admission Class",
        "Previous School",
        "Father Occupation",
        "Mother Occupation",
        "Admission Date"
    ]

    table = Table(
        title="[bold gold1]OFFICIAL ADMISSION RECEIPT[/bold gold1]",
        box=box.ROUNDED,
        border_style="gold1",
        expand=True
    )

    table.add_column("DETAIL", style="cyan", width=22)
    table.add_column("INFORMATION", style="white")

    for label, value in zip(labels, student):
        table.add_row(label, str(value))

    console.print(table)

    console.print(
        Panel(
            Align.center(
                "[bold green]ADMISSION REGISTERED SUCCESSFULLY[/bold green]\n"
                "[dim]Thank you for choosing Ansh Academy.[/dim]"
            ),
            border_style="green"
        )
    )


# ------------------------------------------------------------
# ADD NEW STUDENT
# ------------------------------------------------------------

def add_student():

    show_header()

    console.print(
        Panel(
            "[bold gold1]NEW STUDENT REGISTRATION[/bold gold1]\n"
            "[dim]Please complete all mandatory fields.[/dim]",
            border_style="gold1"
        )
    )

    name = get_required("Student full name: ").title()
    father = get_required("Father's full name: ").title()
    age = get_age()
    phone = get_phone()
    email = get_email()
    address = get_required("Residential address: ").title()
    student_class = get_class()
    previous_school = get_required("Previous school: ").title()
    father_job = get_required("Father's occupation: ").title()
    mother_job = get_required("Mother's occupation: ").title()

    admno = generate_admno()
    admission_date = datetime.now().strftime("%d-%m-%Y")

    student = (
        admno,
        name,
        father,
        age,
        phone,
        email,
        address,
        student_class,
        previous_school,
        father_job,
        mother_job,
        admission_date
    )

    students.append(student)
    save_data()

    show_header()
    show_receipt(student)

    pause()


# ------------------------------------------------------------
# STUDENT DIRECTORY
# ------------------------------------------------------------

def view_students():

    show_header()

    console.print(
        "[bold gold1]STUDENT DIRECTORY[/bold gold1]\n"
    )

    if not students:
        error("No student records available.")
        pause()
        return

    table = Table(
        box=box.ROUNDED,
        border_style="blue",
        expand=True
    )

    table.add_column("ADM NO", style="cyan")
    table.add_column("STUDENT NAME", style="bold white")
    table.add_column("CLASS", style="yellow")
    table.add_column("PHONE", style="green")

    for s in students:
        table.add_row(s[0], s[1], s[7], s[4])

    console.print(table)
    console.print(f"\n[green]Total students: {len(students)}[/green]")

    pause()


# ------------------------------------------------------------
# STUDENT DETAILS
# ------------------------------------------------------------

def display_student(student):

    labels = [
        "Admission Number",
        "Student Name",
        "Father Name",
        "Age",
        "Parent Phone",
        "Parent Email",
        "Address",
        "Admission Class",
        "Previous School",
        "Father Occupation",
        "Mother Occupation",
        "Admission Date"
    ]

    table = Table(box=box.ROUNDED, border_style="gold1")

    table.add_column("FIELD", style="cyan")
    table.add_column("DETAIL", style="white")

    for label, value in zip(labels, student):
        table.add_row(label, str(value))

    console.print(table)


# ------------------------------------------------------------
# SEARCH STUDENT
# ------------------------------------------------------------

def search_student():

    show_header()

    console.print("[bold gold1]SEARCH STUDENT RECORD[/bold gold1]\n")

    keyword = get_required(
        "Enter admission number or student name: "
    ).lower()

    found = [
        s for s in students
        if keyword == s[0].lower()
        or keyword in s[1].lower()
    ]

    if found:
        for student in found:
            display_student(student)
    else:
        error("No matching student found.")

    pause()


# ------------------------------------------------------------
# UPDATE STUDENT
# ------------------------------------------------------------

def update_student():

    show_header()

    admno = get_required("Enter admission number: ").upper()

    for student in students:

        if student[0] == admno:

            display_student(student)

            fields = [
                "Student Name",
                "Father Name",
                "Age",
                "Phone",
                "Email",
                "Address",
                "Class",
                "Previous School",
                "Father Occupation",
                "Mother Occupation"
            ]

            table = Table(title="SELECT FIELD TO UPDATE",
                          box=box.ROUNDED)

            table.add_column("OPTION", style="cyan")
            table.add_column("FIELD", style="white")

            for i, field in enumerate(fields, 1):
                table.add_row(str(i), field)

            console.print(table)

            while True:
                choice = get_required("Choose option (1-10): ")

                if choice.isdigit() and 1 <= int(choice) <= 10:
                    break

                error("Invalid option.")

            index = int(choice)

            if index == 3:
                value = get_age()
            elif index == 4:
                value = get_phone()
            elif index == 5:
                value = get_email()
            elif index == 7:
                value = get_class()
            else:
                value = get_required("Enter updated information: ")

            updated = list(student)
            updated[index] = value

            students[students.index(student)] = tuple(updated)

            save_data()
            success("Student record updated successfully!")

            pause()
            return

    error("Admission number not found.")
    pause()


# ------------------------------------------------------------
# DELETE STUDENT
# ------------------------------------------------------------

def delete_student():

    show_header()

    admno = get_required("Enter admission number to delete: ").upper()

    for student in students:

        if student[0] == admno:

            display_student(student)

            confirm = get_required(
                "Confirm deletion? Type YES to continue: "
            )

            if confirm == "YES":
                students.remove(student)
                save_data()
                success("Student record deleted successfully!")
            else:
                console.print("[yellow]Deletion cancelled.[/yellow]")

            pause()
            return

    error("Student record not found.")
    pause()


# ------------------------------------------------------------
# SUBJECT MANAGEMENT
# ------------------------------------------------------------

def manage_subjects():

    while True:

        show_header()

        console.print(
            Panel(
                "[bold gold1]ACADEMIC SUBJECT MANAGEMENT[/bold gold1]",
                border_style="gold1"
            )
        )

        console.print("[cyan]1.[/cyan] View subjects")
        console.print("[cyan]2.[/cyan] Add subject")
        console.print("[cyan]3.[/cyan] Remove subject")
        console.print("[cyan]4.[/cyan] Back to dashboard")

        choice = get_required("\nSelect option: ")

        if choice == "1":

            table = Table(title="AVAILABLE SUBJECTS",
                          box=box.ROUNDED)

            table.add_column("S.NO", style="cyan")
            table.add_column("SUBJECT", style="white")

            for i, subject in enumerate(sorted(subjects), 1):
                table.add_row(str(i), subject)

            console.print(table)
            pause()

        elif choice == "2":

            subject = get_required("Enter subject name: ").title()

            if subject in subjects:
                error("Subject already exists.")
            else:
                subjects.add(subject)
                save_data()
                success("Subject added successfully.")

            pause()

        elif choice == "3":

            subject = get_required("Enter subject name: ").title()

            if subject in subjects:
                subjects.remove(subject)
                save_data()
                success("Subject removed successfully.")
            else:
                error("Subject does not exist.")

            pause()

        elif choice == "4":
            return

        else:
            error("Invalid option.")
            pause()


# ------------------------------------------------------------
# ADMISSION STATISTICS
# ------------------------------------------------------------

def statistics():

    show_header()

    console.print(
        Panel(
            "[bold gold1]ACADEMIC & ADMISSION REPORT[/bold gold1]",
            border_style="gold1"
        )
    )

    classes = set(s[7] for s in students)

    stats = Table(box=box.ROUNDED, expand=True)

    stats.add_column("CATEGORY", style="cyan")
    stats.add_column("COUNT", style="bold green", justify="right")

    stats.add_row("Total Admissions", str(len(students)))
    stats.add_row("Different Classes", str(len(classes)))
    stats.add_row("Available Subjects", str(len(subjects)))

    console.print(stats)

    if classes:

        class_table = Table(title="CLASS-WISE ADMISSIONS",
                            box=box.ROUNDED)

        class_table.add_column("CLASS", style="cyan")
        class_table.add_column("STUDENTS", style="green")

        for class_name in sorted(classes):
            count = sum(1 for s in students if s[7] == class_name)
            class_table.add_row(class_name, str(count))

        console.print(class_table)

    pause()


# ------------------------------------------------------------
# MAIN DASHBOARD
# ------------------------------------------------------------

def dashboard():

    show_header()

    # Statistics cards
    stats = Table(box=box.ROUNDED, expand=True)

    stats.add_column("TOTAL STUDENTS", justify="center")
    stats.add_column("SUBJECTS", justify="center")
    stats.add_column("SYSTEM STATUS", justify="center")

    stats.add_row(
        f"[bold cyan]{len(students)}[/bold cyan]",
        f"[bold yellow]{len(subjects)}[/bold yellow]",
        "[bold green]ONLINE[/bold green]"
    )

    console.print(stats)

    # Main menu
    menu = Table(
        title="[bold gold1]ADMINISTRATION DASHBOARD[/bold gold1]",
        box=box.ROUNDED,
        border_style="gold1",
        expand=True
    )

    menu.add_column("OPTION", style="bold cyan", width=10)
    menu.add_column("OPERATION", style="white")

    menu.add_row("01", "New Student Admission")
    menu.add_row("02", "Student Directory")
    menu.add_row("03", "Search Student Records")
    menu.add_row("04", "Update Student Information")
    menu.add_row("05", "Delete Student Records")
    menu.add_row("06", "Subject Management")
    menu.add_row("07", "Admission Statistics")
    menu.add_row("08", "Exit Application")

    console.print(menu)

    console.print(
        Align.center("[dim]ANSH ACADEMY | ADMIN PANEL[/dim]")
    )

    return get_required("\n[bold gold1]Select Operation » [/bold gold1]")


# ------------------------------------------------------------
# APPLICATION CONTROLLER
# ------------------------------------------------------------

def main():

    load_data()

    while True:

        choice = dashboard()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            manage_subjects()

        elif choice == "7":
            statistics()

        elif choice == "8":

            save_data()
            show_header()

            console.print(
                Panel(
                    Align.center(
                        "[bold green]SESSION CLOSED SUCCESSFULLY[/bold green]\n\n"
                        "[white]Thank you for using Ansh Academy.[/white]\n"
                        "[gold1]Developed by Ansh Kumar Pandey[/gold1]"
                    ),
                    border_style="gold1",
                    padding=2
                )
            )

            break

        else:
            error("Invalid selection. Please select 1-8.")
            pause()

# ------------------------------------------------------------
# START APPLICATION
# ------------------------------------------------------------

if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        console.print(
            "\n[bold yellow]Application interrupted.[/bold yellow]"
        )
        console.print(
            "[gold1]Thank you for using Ansh Academy![/gold1]"
        )

    except Exception as e:
        console.print(
            f"\n[bold red]Unexpected error: {e}[/bold red]"
        )
