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
    
    
if __name__ == "__main__":
    test1 = Teacher("Paramesh",12)
    print(f"{test1.name} : {test1.class_room}")