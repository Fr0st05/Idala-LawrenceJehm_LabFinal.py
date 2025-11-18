import math

print("STUDENT GRADE MANAGEMENT SYSTEM")
students = []

while True:
# --- Input information of a student. ----

    name = input("Enter Student Name: ")
    prelim = float(input("Enter Prelim Grade: "))
    midterm = float(input("Enter Midterm Grade: "))
    final = float(input("Enter Final Grade: "))

# --- Process the student grade ---
    average = (prelim + midterm + final) / 3

# --- Where the decision is help if a student passed or failed ---
    if average >= 75:
        remarks = "Passed"
    else:
        remarks = "Failed"

# --- Output system of a student ---
    print(f"\nAverage: {average:.2f}")
    print(f"Remark: {remarks}\n")

# --- Store the record of a student ---
    students.append({
        "name": name,
        "average": average,
        "remarks": remarks
    })

# --- Overall summary of a student ---
    print("\n--- SUMMARY REPORT ---")
    print(f"{'Name':<15}{'Average':<10}{'Remarks'}")
    for s in students:
      print(f"{s['name']:<15}{s['average']:<10.2f}{s['remarks']}")

# --- Teacher decide if she/he wants to add another student ---
    again = input("Do you want to add another student?"
                  " (yes/no): ").lower()
    if again == "no":
        break