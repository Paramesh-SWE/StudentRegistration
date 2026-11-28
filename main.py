from typing import List
from students import Student
from courses import Course
from teachers import Teacher
from utils import input_validation
from database import student_worksheet, course_worksheet, teacher_worksheet
import questionary

#Functions (Student)
def add_student() -> Student: 
    name = input_validation("Please enter the Student's Name", str, 5, 30).capitalize()
    std = input_validation("Please enter the Student's Class", int, 1, 12)
    id = input_validation("Please enter the Student ID", int, 1000, 1050)
    
    student = Student(name,std,id)
    last_row = len(student_worksheet.get_all_values()) if len(student_worksheet.get_all_values()) > 1 else 1
    student_worksheet.insert_row(student.get_student_data(), index=last_row+1)
    
    print(f"\nStudent is added successfully.")
    
    return student

def get_student_info() -> str:
    while True:
        try:
            student_id = int(input("\nPlease enter the student id: "))
        except ValueError:
            print("\nPlease enter a valid number.\n")  
        else:
            cell = student_worksheet.find(str(student_id))
            if cell:
                cell_row = student_worksheet.row_values(cell.row)
                return f"\nName: {cell_row[1]}\nClass: {cell_row[2]}\nID: {cell_row[0]}" 
            print(f"\nThe entered {student_id} is not present in the database.")
            
#Functions (Courses)
def add_course() -> Course: 
    course = input_validation("Please enter the course name", str, 5, 20).capitalize()
    
    teachers_list = [teacher[0] for index,teacher in enumerate(teacher_worksheet.get_all_values()[1:])]
    teacher_options = questionary.select("Please select the teacher for the course?", teachers_list).ask()
    
    cell = teacher_worksheet.find(str(teacher_options))
    cell_row = teacher_worksheet.row_values(cell.row)
    teacher = Teacher(cell_row[0],cell_row[1])
    
    course = Course(course,teacher)
    last_row = len(course_worksheet.get_all_values()) if len(course_worksheet.get_all_values()) > 1 else 1
    course_worksheet.insert_row(course.get_course_data(), index=last_row+1)
    
    print(f"Course is added successfully.")
    
    return course

def get_course_info() -> str:
    while True:
        try:
            course_name = input("\nPlease enter the course name: ").capitalize()
        except ValueError:
            print("\nPlease enter a valid course name.\n")  
        else:
            cell = course_worksheet.find(str(course_name))
            if cell:
                cell_row = course_worksheet.row_values(cell.row)
                return f"\nCourse Name: {cell_row[0]}\nTeacher: {cell_row[1]}\nClass: {cell_row[2]}" 
            print(f"\nThe entered {course_name} is not present in the database.")


#Functions (Teachers)
def add_teacher() -> Teacher: 
    name = input_validation("Please enter the teacher name", str, 5, 30).capitalize()
    std = input_validation("Please enter teaching class", int, 1, 12)
    
    teacher = Teacher(name,std)
    last_row = len(teacher_worksheet.get_all_values()) if len(teacher_worksheet.get_all_values()) > 1 else 1
    teacher_worksheet.insert_row(teacher.get_teacher_data(), index=last_row+1)
    
    print(f"Teacher is added successfully.")
    
    return teacher

def get_teacher_info() -> str:
    while True:
        try:
            teacher_name = input("\nPlease enter the teacher name: ").capitalize()
        except ValueError:
            print("\nPlease enter a valid teacher name.\n")  
        else:
            cell = teacher_worksheet.find(str(teacher_name))
            if cell:
                cell_row = teacher_worksheet.row_values(cell.row)
                return f"\nName: {cell_row[0]}\nClass: {cell_row[1]}" 
            print(f"\nThe entered {teacher_name} is not present in the database.")

#Main
students_list = student_worksheet.get_all_values()[1:]
teachers_list = teacher_worksheet.get_all_values()[1:]
courses_list = course_worksheet.get_all_values()[1:]

while True:
    try:
        print("\nWelcome to Student Login Database!")
        options = ["1. Add Students", "2. Enquire Student details", 
                   "3. Add Teachers", "4. Enquire Teacher details", 
                   "5. Add Courses", "6. Enquire Courses details"]
        inp = questionary.select("Please select any of the action:", options).ask()
        
    except ValueError:
        print("\nPlease select a valid option.\n")  
    else:    
        if inp == "1. Add Students":
            add_student()
            
        elif inp == "2. Enquire Student details":
            if len(students_list) > 0:
                print(get_student_info())
                break
            else:
                print(f"\nPlease add students before to enquire.")
                
        elif inp == "3. Add Teachers":
            add_teacher()
            
        elif inp == "4. Enquire Teacher details":
            if len(teachers_list) > 0:
                print(get_teacher_info())
                break
            else:
                print(f"\nPlease add teachers before to enquire.")
                
        elif inp == "5. Add Courses":
            add_course()
            
        elif inp == "6. Enquire Courses details":
            if len(courses_list) > 0:
                print(get_course_info())
                break
            else:
                print(f"\nPlease add courses before to enquire.")
                
        else:
            print("\nPlease select a valid option.\n")