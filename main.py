from students import student_main
from teachers import teacher_main
from courses import course_main
from generic_ws import generic_db
from database import sheet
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
        worksheets = [ws.title for ws in sheet.worksheets()]
        worksheets.append("Worksheet Settings")
        inp = questionary.select("Please select any of the action:", worksheets).ask()
        
    except ValueError:
        print("\nPlease select a valid option.\n")  
    else:    
        if inp == "Students":
            student_main()
            
        elif inp == "Courses":
            course_main()
        
        elif inp == "Teachers":
            teacher_main()
            
        elif inp == "Worksheet Settings":
            worksheet_settings()
            
        else:
            generic_db(inp) 
        
        
                