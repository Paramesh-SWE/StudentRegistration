import gspread
from google.oauth2.service_account import Credentials
from dotenv import load_dotenv
import os
import config

load_dotenv()

scopes = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("credentials.json", scopes = scopes)
client = gspread.authorize(creds)

sheet_id = os.getenv("SHEET_ID")
sheet = client.open_by_key(sheet_id)

# ws = sheet.worksheet("Students")
# ws.resize(rows = 500, cols = 3)

if __name__ == "__main__":   
    try:
        #Create other worksheets
        student_worksheet = sheet.add_worksheet(title = "Students", rows = config.STUDENT_ROWS, cols = config.STUDENT_COLS)
        course_worksheet = sheet.add_worksheet(title = "Courses", rows = config.COURSE_ROWS, cols = config.COURSE_COLS)
        teacher_worksheet = sheet.add_worksheet(title = "Teachers", rows = config.TEACHER_ROWS, cols = config.TEACHER_COLS)
        
        #Delete default worksheet
        sheet.del_worksheet(sheet.get_worksheet(0))
        
        #Create header rows
        student_worksheet.insert_row(["ID", "Name", "Class"], index=1)
        student_worksheet.format("A1:C1", config.header_format)
        student_worksheet.format(f"A2:C{config.STUDENT_ROWS}", config.body_format)
        
        course_worksheet.insert_row(["Course", "Teacher", "Class"], index=1)
        course_worksheet.format("A1:C1", config.header_format)
        course_worksheet.format(f"A2:C{config.COURSE_ROWS}", config.body_format)
        
        teacher_worksheet.insert_row(["Name", "Class", "Course"], index=1)
        teacher_worksheet.format("A1:C1", config.header_format)
        teacher_worksheet.format(f"A2:C{config.TEACHER_ROWS}", config.body_format)
        
    except:
        pass
    
    else:
        student_worksheet = sheet.worksheet("Students")
        course_worksheet = sheet.worksheet("Courses")
        teacher_worksheet = sheet.worksheet("Teachers")
        
else:
    student_worksheet = sheet.worksheet("Students")
    course_worksheet = sheet.worksheet("Courses") 
    teacher_worksheet = sheet.worksheet("Teachers")
        
        

    
    
    
    


    

