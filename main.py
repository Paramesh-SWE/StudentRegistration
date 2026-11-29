from students import add_student, get_student_info, students_list
from teachers import add_teacher, get_teacher_info, teachers_list
from courses import add_course, get_course_info, courses_list
from utils import input_validation
from database import student_worksheet, course_worksheet, teacher_worksheet
import questionary
import os
from worksheet_utils import worksheet_settings

while True:
    print()
    session = questionary.confirm("Want to create or continue a session?").ask()
    os.system("cls" if os.name == "nt" else "clear")
    if not session:
        break

    try:
        print("\nWelcome to Student Login Database!")
        options = ["1. Add Students", "2. Enquire Student details", 
                   "3. Add Teachers", "4. Enquire Teacher details", 
                   "5. Add Courses", "6. Enquire Courses details", 
                   "7. Worksheet Settings", "8. Cancel"]
        inp = questionary.select("Please select any of the action:", options).ask()
        
    except ValueError:
        print("\nPlease select a valid option.\n")  
    else:    
        if inp == "1. Add Students":
            add_student()
            
        elif inp == "2. Enquire Student details":
            if len(students_list) > 0:
                print(get_student_info())
            else:
                print(f"\nPlease add students before to enquire.")
                
        elif inp == "3. Add Teachers":
            add_teacher()
            
        elif inp == "4. Enquire Teacher details":
            if len(teachers_list) > 0:
                print(get_teacher_info())
            else:
                print(f"\nPlease add teachers before to enquire.")
                
        elif inp == "5. Add Courses":
            add_course()
            
        elif inp == "6. Enquire Courses details":
            if len(courses_list) > 0:
                print(get_course_info())
            else:
                print(f"\nPlease add courses before to enquire.")
        
        elif inp == "7. Worksheet Settings":
            worksheet_settings()
                
        else:
            os.system("cls" if os.name == "nt" else "clear")
            break