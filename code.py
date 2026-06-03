# Question 1 - Functions and Exception Handling

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class MissingFileOrFolderError(Exception):
    pass

def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent"
    elif avg >= 75:
        return "B", "Very Good"
    elif avg >= 60:
        return "C", "Good"
    elif avg >= 40:
        return "D", "Average"
    else:
        return "F", "Needs Improvement"

def calculate_fee(tuition_fee, hostel_fee=0, transport_fee=0):
    return tuition_fee + hostel_fee + transport_fee


# Question 2 - Student Data Collection

students = []

print("\n===================================================")
print("      SMART CAMPUS INFORMATION SYSTEM")
print("===================================================")

num_students = int(input("\nEnter Number of Students: "))

for i in range(num_students):

    print("\n===================================================")
    print(f"ENTER DETAILS OF STUDENT {i+1}")
    print("===================================================")

    student_id = int(input("Enter Student ID: "))
    student_name = input("Enter Student Name: ")
    student_age = int(input("Enter Student Age: "))

    print("\n---------- COURSE ENROLLMENT ----------")

    courses = []
    max_courses = 5

    while True:

        if len(courses) >= max_courses:
            print("Maximum Course Limit Reached!")
            break

        course_name = input("Enter Course Name (or 'done' to finish): ")

        if course_name.lower() == "done":
            break

        credits = input("Enter Credit Value: ")

        if not credits.isdigit():
            print("Invalid Credit Value! Skipping...")
            continue

        credits = int(credits)

        if credits <= 0:
            print("Credits Must Be Positive! Skipping...")
            continue

        courses.append((course_name, credits))
        print(f"Course '{course_name}' Added Successfully.")

    marks_dict = {}
    total_marks = 0

    for course, credit in courses:
        marks = float(input(f"Enter Marks for {course}: "))
        marks_dict[course] = marks
        total_marks += marks

    average_marks = total_marks / len(marks_dict)

    grade, remark = calculate_grade(average_marks)

    print("\n---------- FEE DETAILS ----------")

    tuition_fee = float(input("Enter Tuition Fee: "))
    hostel_fee = float(input("Enter Hostel Fee (0 if none): "))
    transport_fee = float(input("Enter Transport Fee (0 if none): "))

    total_fee = calculate_fee(
        tuition_fee,
        hostel_fee,
        transport_fee
    )

    student_record = {
        "ID": student_id,
        "Name": student_name,
        "Age": student_age,
        "Courses": courses,
        "Marks": marks_dict,
        "Average": average_marks,
        "Grade": grade,
        "Remark": remark,
        "Fee": total_fee
    }

    students.append(student_record)

    print("\nStudent Record Stored Successfully!")


while True:

    print("\n===================================================")
    print("                    MAIN MENU")
    print("===================================================")

    print("1. Display Student Records")
    print("2. Sort Student IDs")
    print("3. Search Student ID")
    print("4. Event Participation Analysis")
    print("5. File Handling and Report")
    print("6. Directory Scanning")
    print("7. Performance Analysis")
    print("8. Exit")

    choice = int(input("\nEnter Your Choice: "))

    # Question 3 - Display Student Records

    if choice == 1:

        print("\n===================================================")
        print("               STUDENT RECORDS")
        print("===================================================")

        for student in students:

            print("\n-----------------------------------")
            print("Student ID :", student["ID"])
            print("Name       :", student["Name"])
            print("Age        :", student["Age"])

            print("\nEnrolled Courses:")

            for course, credit in student["Courses"]:
                print(f"{course} - {credit} Credits")

            print("\nMarks:")

            for subject, marks in student["Marks"].items():
                print(subject, ":", marks)

            print("\nAverage :", round(student["Average"], 2))
            print("Grade   :", student["Grade"])
            print("Remark  :", student["Remark"])
            print("Fee     :", student["Fee"])

    # Question 4 - Sorting Student IDs

    elif choice == 2:

        student_ids = [student["ID"] for student in students]

        print("Original IDs:", student_ids)

        bubble_sorted = student_ids.copy()

        n = len(bubble_sorted)

        for i in range(n):
            for j in range(0, n - i - 1):
                if bubble_sorted[j] > bubble_sorted[j + 1]:
                    bubble_sorted[j], bubble_sorted[j + 1] = bubble_sorted[j + 1], bubble_sorted[j]

        print("Bubble Sorted IDs:", bubble_sorted)

        selection_sorted = student_ids.copy()

        for i in range(len(selection_sorted)):
            min_index = i

            for j in range(i + 1, len(selection_sorted)):
                if selection_sorted[j] < selection_sorted[min_index]:
                    min_index = j

            selection_sorted[i], selection_sorted[min_index] = (
                selection_sorted[min_index],
                selection_sorted[i]
            )

        print("Selection Sorted IDs:", selection_sorted)

    # Question 5 - Searching Student ID

    elif choice == 3:

        student_ids = [student["ID"] for student in students]
        student_ids.sort()

        target = int(input("Enter Student ID to Search: "))

        found = False

        for i in range(len(student_ids)):
            if student_ids[i] == target:
                print("Linear Search: ID Found at Index", i)
                found = True
                break

        if not found:
            print("Linear Search: ID Not Found")

        low = 0
        high = len(student_ids) - 1
        found_index = -1

        while low <= high:

            mid = (low + high) // 2

            if student_ids[mid] == target:
                found_index = mid
                break

            elif student_ids[mid] < target:
                low = mid + 1

            else:
                high = mid - 1

        if found_index != -1:
            print("Binary Search: ID Found at Index", found_index)
        else:
            print("Binary Search: ID Not Found")

    # Question 6 - Set Operations

    elif choice == 4:

        event_A = set()
        event_B = set()

        countA = int(input("Enter Participants Count for Event A: "))

        for i in range(countA):
            event_A.add(input(f"Enter Participant {i+1}: "))

        countB = int(input("Enter Participants Count for Event B: "))

        for i in range(countB):
            event_B.add(input(f"Enter Participant {i+1}: "))

        print("Common Participants:", event_A & event_B)
        print("All Participants:", event_A | event_B)
        print("Only Event A Participants:", event_A - event_B)

    # Question 7 - File Handling

    elif choice == 5:

        with open("student_records.txt", "w") as file:

            file.write("ID,Name,Age,Average,Grade,Fee\n")

            for student in students:
                file.write(
                    f"{student['ID']},{student['Name']},{student['Age']},{student['Average']},{student['Grade']},{student['Fee']}\n"
                )

        print("Student Records Written Successfully!")

        with open("student_records.txt", "r") as file:
            for line in file:
                print(line.strip())

    # Question 8 - Directory Scanning

    elif choice == 6:

        directory_path = input("Enter Directory Path to Scan: ")

        try:

            if not os.path.exists(directory_path):
                raise FileNotFoundError(f"Invalid Directory Path: {directory_path}")

            for root, dirs, files in os.walk(directory_path):

                level = root.replace(directory_path, "").count(os.sep)
                indent = " " * 4 * level

                print(f"{indent}{os.path.basename(root)}/")

                sub_indent = " " * 4 * (level + 1)

                for f in files:
                    print(f"{sub_indent}{f}")

                if not files and not dirs:
                    raise MissingFileOrFolderError(
                        f"Empty Folder Detected: {root}"
                    )

        except FileNotFoundError as e:
            print("Error:", e)

        except MissingFileOrFolderError as e:
            print("Custom Error:", e)

        except Exception as e:
            print("Unexpected Error:", e)

    # Question 9 - NumPy, Pandas, Matplotlib

    elif choice == 7:

        records = []

        for student in students:

            row = {"Name": student["Name"]}

            for subject, marks in student["Marks"].items():
                row[subject] = marks

            records.append(row)

        df = pd.DataFrame(records)

        print(df)

        numeric_df = df.drop(columns=["Name"])

        print(numeric_df.describe())

        scores = numeric_df.to_numpy()

        mean_scores = np.mean(scores, axis=0)

        subjects = numeric_df.columns

        plt.bar(subjects, mean_scores)
        plt.title("Average Scores Per Course")
        plt.show()

    # Question 10 - Exit

    elif choice == 8:

        print("Exiting Smart Campus System...")
        break

    else:
        print("Invalid Choice!")

print("\nPROGRAM EXECUTION COMPLETED")