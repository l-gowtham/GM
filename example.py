# Student Marks Management System

print("===== STUDENT MARKS MANAGEMENT =====")

# Get student details
name = input("Enter Student Name: ")

# Get subject marks
python = int(input("Enter Python Marks: "))
sql = int(input("Enter SQL Marks: "))
statistics = int(input("Enter Statistics Marks: "))

# Calculate total and average
total = python + sql + statistics
average = total / 3

# Calculate grade
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "F"

# Check pass or fail
if python >= 35 and sql >= 35 and statistics >= 35:
    result = "PASS"
else:
    result = "FAIL"

# Display results
print("\n===== STUDENT RESULT =====")
print("Student Name:", name)
print("Python Marks:", python)
print("SQL Marks:", sql)
print("Statistics Marks:", statistics)
print("Total Marks:", total)
print("Average:", round(average, 2))
print("Grade:", grade)
print("Result:", result)