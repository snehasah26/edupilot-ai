
# EduPilot AI - Student Profile System

def student_profile(name, course, year, attendance):

    print("\n===== STUDENT PROFILE =====")
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)
    print("Attendance:", attendance, "%")

    if attendance >= 75:
        print("Status: Eligible")
    else:
        print("Status: Attendance Shortage")


subjects = ["Python", "Java", "DBMS", "DSA"]

print("Welcome to EduPilot AI!")

student_profile("Sneha", "B.Tech CSE", 2, 80)

print("\n===== SUBJECTS =====")

for subject in subjects:
    print("-", subject)
