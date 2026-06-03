import os
import copy
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


students_records = []
course_enrollments = []
student_ids = [105, 102, 110, 108, 101, 115]


class MissingFileOrFolderError(Exception):
    pass


def register_student():
    print("\n--- Student Registration & Grading ---")
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    try:
        score = float(input("Enter exam score (0-100): "))
        age = int(input("Enter age: "))
    except ValueError:
        print("Invalid input! Numeric values expected.")
        return

    if 90 <= score <= 100:
        grade, remark = "A", "Excellent"
    elif score >= 75:
        grade, remark = "B", "Very Good"
    elif score >= 60:
        grade, remark = "C", "Good"
    elif score >= 40:
        grade, remark = "D", "Average"
    else:
        grade, remark = "F", "Needs Improvement"

    print(f"Assigned Grade: {grade} ({remark})")
    
    students_records.append({"name": name, "age": age, "grade": grade, "score": score})
    print(f"Student {name} successfully added.")


def manage_enrollment():
    print("\n--- Course Enrollment Management ---")
    max_courses = 5
    while True:
        if len(course_enrollments) >= max_courses:
            print("Maximum course limit reached!")
            break
        
        course_name = input("Enter course name ('done' to finish): ").strip()
        if course_name.lower() == "done":
            break
        if not course_name:
            continue
            
        credits = input("Enter credit value: ").strip()
        if not credits.isdigit() or int(credits) <= 0:
            print("Invalid credit value! Skipping entry...")
            continue
            
        course_enrollments.append((course_name, int(credits)))
        print(f"Course '{course_name}' added.\n")


def search_sort_ids():
    print("\n--- Student ID Organizer ---")
    # Make a copy so the master array order isn't permanently broken
    copy_ids = copy.deepcopy(student_ids)
    print("Original IDs:", copy_ids)
    

    n = len(copy_ids)
    for i in range(n):
        for j in range(0, n-i-1):
            if copy_ids[j] > copy_ids[j+1]:
                copy_ids[j], copy_ids[j+1] = copy_ids[j+1], copy_ids[j]
    print("Sorted IDs:  ", copy_ids)
    
    try:
        target = int(input("Enter target ID to search: "))
    except ValueError:
        print("Invalid numerical ID.")
        return

    # Binary Search implementation
    low, high, found_index = 0, len(copy_ids) - 1, -1
    while low <= high:
        mid = (low + high) // 2
        if copy_ids[mid] == target:
            found_index = mid
            break
        elif copy_ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    if found_index != -1:
        print(f"ID {target} found at index {found_index} of the sorted list.")
    else:
        print("ID not found.")


def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    return tuition_fee + hostel_fee + transportation_fee

def run_fee_calculator():
    print("\n--- Fee Calculation Utility ---")
    try:
        tuition = float(input("Enter Tuition Fee: "))
        hostel = float(input("Enter Hostel Fee (0 to skip): ") or 0)
        transport = float(input("Enter Transportation Fee (0 to skip): ") or 0)
        total = calculate_fee(tuition, hostel, transport)
        print(f"Calculated Total Fee Structure: INR {total}")
    except ValueError:
        print("Invalid numerical value.")


def handle_file_records():
    print("\n--- File Handling Management ---")
    filename = "student_records.txt"
    
    with open(filename, "w") as file:
        file.write("ID,Name,Marks\n")
        file.write("101,Arjun,85\n")
        file.write("102,Meera,92\n")
        file.write("103,Ravi,76\n")
        file.write("104,Anita,89\n")
        for index, s in enumerate(students_records, start=105):
            file.write(f"{index},{s['name']},{s['score']}\n")
    print(f"Sync complete. Session saved to '{filename}'.")

    with open(filename, "r") as file:
        records = file.readlines()
    
    print("\nFile contents processing:")
    for r in records:
        print(r.strip())


def scan_directory():
    print("\n--- Project Repository Scanning ---")
    path = input("Enter directory path to verify structure: ").strip()
    # type 'example' for example file 
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Invalid directory path: {path}")
            
        for root, dirs, files in os.walk(path):
            level = root.replace(path, "").count(os.sep)
            indent = " " * 4 * level
            print(f"{indent}{os.path.basename(root)}/")
            for f in files:
                print(f"{' ' * 4 * (level + 1)}{f}")
            if not files and not dirs:
                raise MissingFileOrFolderError(f"Empty folder detected: {root}")
    except FileNotFoundError as e:
        print(f"Error captured: {e}")
    except MissingFileOrFolderError as e:
        print(f"Custom Rule Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")


def data_analytics():
    print("\n--- Performance Data Analytics ---")
    csv_file = "student_performance.csv"

    try:
        df = pd.read_csv(csv_file)
        print("\nData Framework Head Summary:\n", df.head())
        
        scores = df[["Math", "Science", "English"]].to_numpy()
        print("\nCalculated Means (Math, Sci, Eng):", np.mean(scores, axis=0))
        
        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar")
        plt.title("Student Analytics Dashboard Evaluation")
        plt.ylabel("Performance Metrics Scale")
        plt.tight_layout()
        print("Displaying plots... close plot window to return to menu.")
        plt.show()
    except Exception as e:
        print(f"Engine Processing Issue: {e}")


def main_dashboard():
    while True:
        print("\n===========================================")
        print("   SMART CAMPUS SYSTEM DASHBOARD   ")
        print("===========================================")
        print("1. Register Student & Compute Grades")
        print("2. Manage Course Enrollments")
        print("3. Sort & Search Student IDs")
        print("4. Calculate Total Academic Fee")
        print("5. Synchronize & Read File Records")
        print("6. Scan Project Architecture Directory")
        print("7. Execute Performance Analytics & Plots")
        print("8. Exit Application")
        print("===========================================")
        
        choice = int(input("Enter choice (1-8): "))
        if choice == 1: register_student()
        elif choice == 2: manage_enrollment()
        elif choice == 3: search_sort_ids()
        elif choice == 4: run_fee_calculator()
        elif choice == 5: handle_file_records()
        elif choice == 6: scan_directory()
        elif choice == 7: data_analytics()
        elif choice == 8:
            print("Quitting Smart Campus Dashboard...")
            break
        else:
            print("Invalid input!")

if __name__ == "__main__":
    main_dashboard()