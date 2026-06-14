student_grades =  {}

#Add new student
name = input("Enter student name:");
grade = input("Enter your grade:");
student_grades[name] = grade;

#update existing grade
update_name = input("Enter student name update :");
if update_name in student_grades:
    new_grade = input("Enter new grade:");
    student_grades[update_name] = new_grade;
else:
    print("student not found");


#Print all student grade

print("\nstudent Grades:");
for student, grade in student_grades.items():
    print(student, ";", grade);