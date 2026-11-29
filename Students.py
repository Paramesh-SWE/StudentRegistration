from utils import input_validation
from database import student_worksheet
import questionary

class Student:
    def __init__(self, name: str, class_room: int, id: int):
        self.name = name
        self.class_room = class_room
        self.id = id
        
    def get_name(self) -> str:
        return f"The student name is {self.name}"
    
    def get_class(self) -> str:
        return f"The student classroom is {self.class_room}"
    
    def get_id(self) -> str:
        return f"The student ID is {self.id}"
        
    def get_student_data(self) -> List[str | int]:
        return [self.id,self.name,self.class_room]
    
    
students_list = student_worksheet.get_all_values()[1:]

def student_main():
    options = ["1. Add Student", "2. Fetch Student Information"]
    inp = questionary.select("Please select any of the action:", options).ask()
    
    if inp == "1. Add Student":
        add_student()
    elif inp == "2. Fetch Student Information":
        if len(students_list) > 0:
            print(get_student_info())
        else:
            print(f"\nPlease add students before to enquire.")
            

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

if __name__ == "__main__":
    test1 = Student("Paramesh",12,38)
    print(test1.name)
    print(test1.class_room)
    print(test1.id)
    print(test1.get_name())
    print(test1.get_student_details())