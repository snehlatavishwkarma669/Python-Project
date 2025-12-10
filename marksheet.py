college_name = "Sagar Institute of Science and Technology, Gandhi Nagar, Bhopal"

student_name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")
course = input("Enter Course/Class: ")

subjects = ["Hindi", "English", "Maths", "Science", "Computer"]
marks = []
for sub in subjects:
    while True:
        try:
            m = int(input(f"Enter marks for {sub} (0-100): "))
            if 0 <= m <= 100:
                marks.append(m)
                break
            else:
                print("Enter a value between 0 and 100.")
        except ValueError:
            print("Please enter an integer.")
total_marks = sum(marks)
max_total = len(subjects) * 100
percentage = (total_marks / max_total) * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"
print("\n======================================================")
print(f"                 {college_name}")
print("======================================================")
print("                     MARK SHEET")
print("------------------------------------------------------")
print(f"Student Name : {student_name}")
print(f"Roll Number  : {roll_no}")
print(f"Course/Class : {course}")
print("------------------------------------------------------")
print("Subjects           Marks")
print("------------------------------------------------------")

for sub, mark in zip(subjects, marks):
    print(f"{sub:15}   {mark}")

print("------------------------------------------------------")
print(f"Total Marks: {total_marks} / {max_total}")
print(f"Percentage:  {percentage:.2f}%")
print(f"Grade:       {grade}")
print("======================================================")
print("                 End of Marksheet")
print("======================================================")
