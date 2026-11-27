class Student:

    def __init__(self,name,rollNumber,course,marks):
        self.rollNumber = rollNumber
        self.name = name
        self.course = course
        self.marks = marks


    def dispalyDetails(self):
        print(f"student name : {self.name}")
        print(f"student RollNumber :{self.rollNumber} ")
        print(f"student course : {self.course}")
        print(f"student marks : {self.marks}")
        print("-------------------------------------------")
    

        