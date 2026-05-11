# ============================================================
#   ATTENDANCE TRACKING SYSTEM
#   PROG103 - Structured Programming Assignment
#   SDG Goal 4: Quality Education

#     CONSTANTS
SCHOOL_NAME = "Sierra Leone Community Academy"
STATUSES    = {"P": "Present", "A": "Absent", "L": "Late"}


#        FUNCTIONS

def display_header():
    """Prints a formatted application header."""
    print("=" * 55)
    print(f"     {SCHOOL_NAME}")
    print("       ATTENDANCE TRACKING SYSTEM")
    print("       SDG 4 - Quality Education")
    print("=" * 55)


def get_valid_integer(prompt, minimum=1):
    """
    Repeatedly asks for an integer >= minimum.
    Demonstrates: loop + decision (if/else).
    """
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) >= minimum:
            return int(value)
        else:
            print(f"  [!] Please enter a whole number of {minimum} or more.\n")


def collect_students(num_students):
    """
    Collects student names and returns them as a list.
    Demonstrates: loop, input, list.
    """
    students = []
    print(f"\n  Enter the names of {num_students} student(s):\n")
    for i in range(1, num_students + 1):
        name = input(f"    Student {i}: ").strip()
        if name == "":
            name = f"Student_{i}"          # default if blank
        students.append(name)
    return students


def mark_attendance(students):
    """
    Loops through every student and records their attendance status.
    Demonstrates: loop, if/elif/else, dictionary.
    Returns a dict  {student_name: status_code}.
    """
    attendance = {}
    print("\n" + "-" * 55)
    print("  MARK ATTENDANCE")
    print("  Options: P = Present | A = Absent | L = Late")
    print("-" * 55)

    for student in students:
        while True:
            code = input(f"  {student}: ").strip().upper()
            if code == "P":
                attendance[student] = "P"
                break
            elif code == "A":
                attendance[student] = "A"
                break
            elif code == "L":
                attendance[student] = "L"
                break
            else:
                print("    [!] Invalid input. Enter P, A, or L.\n")

    return attendance


def calculate_summary(attendance):
    """
    Counts present, absent, and late students.
    Demonstrates: loop, if/elif/else, arithmetic.
    Returns a summary dictionary.
    """
    total   = len(attendance)
    present = 0
    absent  = 0
    late    = 0

    for status in attendance.values():
        if status == "P":
            present += 1
        elif status == "A":
            absent += 1
        elif status == "L":
            late += 1

    attendance_rate = (present / total * 100) if total > 0 else 0

    return {
        "total":   total,
        "present": present,
        "absent":  absent,
        "late":    late,
        "rate":    round(attendance_rate, 2),
    }


def display_report(class_name, date, attendance, summary):
    """
    Displays a formatted attendance report.
    Demonstrates: loop, if/elif/else, formatted output.
    """
    print("\n" + "=" * 55)
    print("           ATTENDANCE REPORT")
    print("=" * 55)
    print(f"  Class : {class_name}")
    print(f"  Date  : {date}")
    print("-" * 55)
    print(f"  {'#':<4} {'Student Name':<25} {'Status':<10}")
    print("-" * 55)

    for index, (student, code) in enumerate(attendance.items(), start=1):
        status_label = STATUSES[code]

        # Highlight absent students
        if code == "P":
            marker = " "
        elif code == "L":
            marker = "*"         # flag late students
        else:
            marker = "!"         # flag absent students

        print(f"  {index:<4} {student:<25} {status_label:<10} {marker}")

    print("-" * 55)
    print(f"  Total Students  : {summary['total']}")
    print(f"  Present         : {summary['present']}")
    print(f"  Absent          : {summary['absent']}")
    print(f"  Late            : {summary['late']}")
    print(f"  Attendance Rate : {summary['rate']}%")
    print("-" * 55)

    # Performance feedback using if/elif/else
    rate = summary["rate"]
    if rate == 100:
        print("  [+] EXCELLENT! Full attendance today.")
    elif rate >= 75:
        print("  [+] GOOD attendance rate.")
    elif rate >= 50:
        print("  [~] FAIR attendance. Follow up with absent students.")
    else:
        print("  [-] POOR attendance. Immediate action recommended.")

    print("  * = Late   ! = Absent")
    print("=" * 55)


def run_another_class():
    """
    Asks if the user wants to track attendance for another class.
    Demonstrates: if/else.
    """
    answer = input("\n  Track attendance for another class? (Y/N): ").strip().upper()
    if answer == "Y":
        return True
    else:
        return False


#  MAIN PROGRAM

def main():
    display_header()
    print("\n  Welcome! This system helps track student attendance")
    print("  and supports SDG 4 – Quality Education by ensuring")
    print("  every learner's presence is recorded and monitored.")

    continue_program = True

    while continue_program:
        print("\n" + "-" * 55)

        # --- Collect class information ---
        class_name = input("  Enter Class / Subject name: ").strip()
        if class_name == "":
            class_name = "General Class"

        date = input("  Enter Date (e.g., 11-May-2026): ").strip()
        if date == "":
            date = "Today"

        num_students = get_valid_integer("  Number of students: ")

        # --- Collect student names ---
        students = collect_students(num_students)

        # --- Mark attendance ---
        attendance = mark_attendance(students)

        # --- Calculate summary ---
        summary = calculate_summary(attendance)

        # --- Display report ---
        display_report(class_name, date, attendance, summary)

        # --- Continue or exit ---
        continue_program = run_another_class()

    print("\n  Thank you for using the Attendance Tracking System.")
    print(f"  {SCHOOL_NAME} – Empowering learners every day.")
    print("=" * 55 + "\n")


# Entry point
if __name__ == "__main__":
    main()
