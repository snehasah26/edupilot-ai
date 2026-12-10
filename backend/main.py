
# EduPilot AI - First Python Program

print("================================")
print("       Welcome to EduPilot AI")
print("================================")

project_name = "EduPilot AI"
language = "Python"
purpose = "AI-powered Student Companion"

print("Project:", project_name)
print("Backend Language:", language)
print("Purpose:", purpose)

print("\nEduPilot AI backend is starting...")
print("Setup completed successfully!")


# Student Information

student_name = "Sneha"
college = "Symbiosis Institute of Technology"
course = "B.Tech Computer Science"
year = 2

print("\n--- Student Information ---")
print("Name:", student_name)
print("College:", college)
print("Course:", course)
print("Year:", year)



# Python Data Types

name = "Sneha"
age = 20
cgpa = 8.5
is_student = True

print("\n--- Python Data Types ---")

print(name, type(name))
print(age, type(age))
print(cgpa, type(cgpa))
print(is_student, type(is_student))



# Attendance Eligibility

attendance = 60

print("\n--- Attendance Checker ---")

if attendance >= 75:
    print("You are eligible for the examination!")
else:
    print("Your attendance is below 75%.")


# Student Subjects

subjects = ["Python", "Java", "DBMS", "Operating System", "DSA"]

print("\n--- My Subjects ---")

for subject in subjects:
    print(subject)

count = 1

print("\n--- Counting ---")

while count <= 5:
    print(count)
    count = count + 1


# Python Functions

def greet_student(name):
    print("\nWelcome to EduPilot AI,", name)

greet_student("Sneha")
greet_student("Student")

