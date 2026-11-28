from teachers import Teacher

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


if __name__ == "__main__":
    test = Teacher("Gary Kirsten",12)
    test1 = Course("Paramesh",test)
    print(f"{test1.course} : {test1.teacher} : {test1.class_room}")