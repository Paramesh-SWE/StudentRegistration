from utils import input_validation
from database import teacher_worksheet
import questionary

class Teacher:
    def __init__(self, name: str, class_room: int):
        self.name = name
        self.class_room = class_room
  
    def get_name(self) -> str:
        return f"The Teacher name is {self.name}"
    
    def get_class(self) -> str:
        return f"The Teacher's classroom is {self.class_room}"
          
    def get_teacher_data(self) -> List[str | int]:
        return [self.name,self.class_room]
    
teachers_list = teacher_worksheet.get_all_values()[1:]

def teacher_main():
    options = ["1. Add Teacher", "2. Fetch Teacher Information"]
    inp = questionary.select("Please select any of the action:", options).ask()
    
    if inp == "1. Add Teacher":
        add_teacher()
    elif inp == "2. Fetch Teacher Information":
        if len(teachers_list) > 0:
            print(get_teacher_info())
        else:
            print(f"\nPlease add teachers before to enquire.")
    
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
    
if __name__ == "__main__":
    test1 = Teacher("Paramesh",12)
    print(f"{test1.name} : {test1.class_room}")