# Updated formatting for better readability
print("=== Enrollment System ===")

full_name = input("Enter full name: ")
address = input("Enter address: ")
age = input("Enter age: ")

print("\nAvailable Courses:")
print("1. BSIT")
print("2. BSCS")
print("3. BSIS")

course_choice = input("Select a course (1-3): ")

courses = {
	"1": "BSIT",
	"2": "BSCS",
	"3": "BSIS"
}

course = courses.get(course_choice, "Unknown Course")

subjects = int(input("Enter number of subjects: "))
rate_per_subject = 1500
total_payment = subjects * rate_per_subject

print("\n=== Enrollment Summary ===")
print(f"Full Name: {full_name}")
print(f"Course: {course}")
print(f"Total Payment: {total_payment}")
