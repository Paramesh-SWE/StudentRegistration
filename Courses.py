from teachers import Teacher
from utils import input_validation
from database import course_worksheet, teacher_worksheet
import questionary

class Course:
    def __init__(self, course: str, teacher: Teacher):
        self.course = course
        self.teacher = teacher.name
        self.class_room = teacher.class_room
        
        
    def get_course(self) -> str:
        return f"{self.name}"
    
    def get_class(self) -> str:
        return f"{self.class_room}"
    
    def get_teacher(self) -> str:
        return f"{self.teacher}"
        
    def get_course_data(self) -> List[str | int]:
        return [self.course,self.teacher,self.class_room]


courses_list = course_worksheet.get_all_values()[1:]
teachers_list = teacher_worksheet.get_all_values()[1:]

def course_main():
    options = ["1. Add Course", "2. Fetch Course Information"]
    inp = questionary.select("Please select any of the action:", options).ask()
    
    if inp == "1. Add Course":
        add_course()
    elif inp == "2. Fetch Course Information":
        if len(courses_list) > 0:
            print(get_course_info())
        else:
            print(f"\nPlease add courses before to enquire.")

def add_course() -> Course: 
    course = input_validation("Please enter the course name", str, 5, 20).capitalize()
    
    teachers_list = [teacher[0] for teacher in teacher_worksheet.get_all_values()[1:]]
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


if __name__ == "__main__":
    test = Teacher("Gary Kirsten",12)
    test1 = Course("Paramesh",test)
    print(f"{test1.course} : {test1.teacher} : {test1.class_room}")