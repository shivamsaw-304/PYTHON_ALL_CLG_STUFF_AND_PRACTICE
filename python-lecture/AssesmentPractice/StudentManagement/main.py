from student import Student
import math
import random
import datetime
from datetime import date


# s1 = Student("shivam", 2601171,"MCA",34)
# s2 = Student("saurav", 2601181 ,"MCA",53)
# s3 = Student("ajay",2601200,"Mca",78)

# s1.dispalyDetails()
# s2.dispalyDetails()
# s3.dispalyDetails()

for i in range(5):
  
    name = input("enter name : ")
    rollNumber  = int(input("enter roll number : "))
    course = input("enter course name : ")
    marks = int(input("enter marks : "))
    si = Student(name=name,rollNumber=rollNumber,course=course,marks=marks)
    print("--------------")

currDate = datetime.date.today()
# print(currDate)
for i in range(10):
    update  = currDate + datetime.timedelta(days=i)
    print(update)

