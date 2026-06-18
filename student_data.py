def calculate_grade(percentage):
    """Assigns a grade based on the percentage"""
    if percentage >= 90:
        return 'A'
    elif percentage >= 80:
        return 'B'
    elif percentage >= 70:
        return 'C'
    elif percentage >= 60:
        return 'D'
    else:
        return 'Fail'

# 1. Student database system

def add_student(student_db):
    name = input("Enter student name:").strip()
    Marks_input = input("Enter Marks separated by commas:")
    Marks = [float(m.strip()) for m in Marks_input.strip(",")]
    student_db[name] = Marks
    print(f"Record Successfully added for {name}!")

# 2. view all records

def view_all_student(student_db):
    if not student_db:
        print("doesn't any record")
    else:
        for name,marks in student_db.items():
            total_marks = sum(marks)
            average_marks = total_marks/len(marks)
            grade = calculate_grade(average_marks)
            print(f"Name: {name}, Marks: {marks}, Average: {average_marks:.2f}, Grade: {grade}")

# 3. save record to file 

def save_record_to_file(student_db,filename= "student_records.txt"):
    with open(filename,"w") as f:
        for name,marks in student_db.items():
            total_marks = sum(marks)
            average_marks = total_marks/len(marks)
            grade = calculate_grade(average_marks)
            f.write(f"Name: {name},Marks:{marks},Average: {average_marks:.0f}, Grade: {grade}\n")
            print("Records saved successfully to file.")


student_db = {"vinit":[85,75], "rahul": [90,65],"priya": [78,78]}
print(save_record_to_file(student_db))





