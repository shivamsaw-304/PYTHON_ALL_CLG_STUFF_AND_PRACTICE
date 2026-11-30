# Python Assessment 2 – Practice Question Papers
# 5 practice papers · 40 marks each · Python · Based on your assessment pattern
# Paper 1: Student Admission and Result Management System
# 40 Marks
# Easy – 8 Marks
# Q1. Student class and constructor (4 marks)

# Create a Student class with a constructor to initialize:
# - Roll number
# - Student name
# - Marks
# - Admission date
# Q2. Object creation and display (4 marks)

# Create a student object and display all student details using a display() method.
# Moderate – 20 Marks
# Q3. Getter and setter (4 marks)

# Implement a getter and setter for marks. The setter should accept marks only between 0 and 100.

# Q4. Grade calculation (4 marks)

# Create a calculate_grade() method using the following criteria:
# Marks	Grade
# 90–100	A
# 75–89	B
# 60–74	C
# 40–59	D
# Below 40	F

# Q5. Composition / delegation (4 marks)

# Create a Result class that contains a Student object. Use the student object to display details and calculate the student's grade.

# Q6. Exception handling (4 marks)

# Handle invalid marks entered by the user. Display an appropriate message if marks are negative, greater than 100, or entered in an invalid format.

# Q7. Module usage (4 marks)

# Create a separate grade.py module containing the grade calculation function. Import the module into main.py and calculate the student's grade.

# Also use the datetime module to store the admission date.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create a SportsStudent class that inherits from Student. Add a sports score and display the student's academic and sports details.

# Q9. Class method (4 marks)

# Create a class method from_input() that accepts student details from the user and returns a student object.

# Q10. Multithreading (4 marks)

# Create two threads:
# - One thread generates the student's result report.
# - Another thread displays the student's admission details.
# Use time.sleep() to simulate processing and join() to wait for both threads to complete.

# Paper 2: Bank Account Management System
# 40 Marks
# Easy – 8 Marks
# Q1. BankAccount class (4 marks)

# Create a BankAccount class with a constructor to initialize account number, account holder name and balance.

# Q2. Object creation and display (4 marks)

# Create an account object and display account details using a method.
# Moderate – 20 Marks
# Q3. Encapsulation (4 marks)

# Make the balance a private attribute. Implement getter and setter methods. The setter should not allow a negative balance.

# Q4. Business logic (4 marks)

# Implement the following methods:
# - deposit(amount)
# - withdraw(amount)
# Ensure that withdrawal is allowed only when sufficient balance is available.

# Q5. Composition (4 marks)

# Create a Bank class that contains multiple bank account objects in a list. Implement a method to display all accounts.

# Q6. Exception handling (4 marks)

# Handle invalid deposit and withdrawal amounts. Raise and handle an exception when the withdrawal amount exceeds the available balance.

# Q7. Module usage (4 marks)

# Use the random module to generate a random account number.

# Use the datetime module to store the account opening date.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create a SavingsAccount class that inherits from BankAccount. Add an interest rate and implement a method to calculate interest.

# Q9. Operator overloading (4 marks)

# Overload the + operator to add the balances of two bank account objects and return their total balance.

# Q10. Multithreading (4 marks)

# Create two threads to generate account statements for two different accounts.

# Use sleep() to simulate statement generation and join() to ensure both statements are completed.

# Paper 3: Hospital Patient Management System
# 40 Marks
# Easy – 8 Marks
# Q1. Patient class (4 marks)

# Create a Patient class with a constructor to initialize patient ID, patient name, age and admission date.

# Q2. Display patient details (4 marks)

# Create a patient object and display all details using a method.
# Moderate – 20 Marks
# Q3. Getter and setter (4 marks)

# Implement getter and setter methods for patient age. The setter should reject invalid ages.

# Q4. Business logic (4 marks)

# Create a method to calculate the patient's hospital bill based on the number of days admitted and the daily room charge.

# Q5. Composition (4 marks)

# Create a MedicalRecord class containing a patient object and a list of medical reports. Display the patient's details and medical reports.

# Q6. Exception handling (4 marks)

# Handle invalid patient age, negative room charges and invalid admission dates.

# Q7. Module usage (4 marks)

# Create a bill.py module containing a function to calculate the hospital bill. Import it into the main program.

# Use datetime to calculate the number of days between admission and discharge.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create an EmergencyPatient class that inherits from Patient. Add an emergency charge and calculate the total bill.

# Q9. Custom exception (4 marks)

# Create a custom exception InvalidPatientAgeError. Raise it when the patient's age is invalid and handle it in the main program.

# Q10. Multithreading (4 marks)

# Create two threads:
# - Generate the patient's medical report.
# - Calculate and display the hospital bill.
# Use sleep() and join() to manage the execution of both threads.

# Paper 4: Online Shopping and Order Management System
# 40 Marks
# Easy – 8 Marks
# Q1. Product class (4 marks)

# Create a Product class with a constructor to initialize product ID, product name, price and quantity.

# Q2. Object creation and display (4 marks)

# Create a product object and display product details using a method.
# Moderate – 20 Marks
# Q3. Encapsulation (4 marks)

# Make the product price a private attribute. Implement getter and setter methods to ensure the price is greater than zero.

# Q4. Business logic (4 marks)

# Create a method to calculate the total price of a product based on its price and quantity.

# Q5. Composition (4 marks)

# Create an Order class containing multiple product objects. Calculate and display the total order amount.

# Q6. Exception handling (4 marks)

# Handle invalid product quantity and price. Raise an exception if the requested quantity is greater than the available stock.

# Q7. Module usage (4 marks)

# Use the random module to generate an order ID.

# Use the datetime module to store the order date and time.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create a DiscountedProduct class that inherits from Product. Add a discount percentage and calculate the discounted price.

# Q9. Operator overloading (4 marks)

# Overload the + operator to combine two product objects and return the total price of both products.

# Q10. Multithreading (4 marks)

# Create two threads:
# - One thread processes the order.
# - Another thread generates the invoice.
# Use sleep() to simulate processing and join() to wait for both threads.

# Paper 5: Library Management System
# 40 Marks
# Easy – 8 Marks
# Q1. Book class (4 marks)

# Create a Book class with a constructor to initialize book ID, title, author and availability status.

# Q2. Object creation and display (4 marks)

# Create a book object and display its details using a method.
# Moderate – 20 Marks
# Q3. Getter and setter (4 marks)

# Implement getter and setter methods for book availability. Ensure that availability can only be True or False.

# Q4. Business logic (4 marks)

# Implement the following methods:
# - issue_book()
# - return_book()
# Update the availability status accordingly.

# Q5. Composition (4 marks)

# Create a Library class containing multiple book objects. Implement methods to add books and display all available books.

# Q6. Exception handling (4 marks)

# Handle attempts to issue an unavailable book and attempts to return a book that has not been issued.

# Q7. Module usage (4 marks)

# Create a separate library_utils.py module containing a function to generate a book ID.

# Use the datetime module to store the issue date and calculate the due date.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create a ReferenceBook class that inherits from Book. Override the issue_book() method so that reference books cannot be issued for home use.

# Q9. Class method (4 marks)

# Create a class method from_input() that accepts book details from the user and returns a book object.

# Q10. Multithreading (4 marks)

# Create two threads:
# - Generate a list of overdue books.
# - Generate a library issue report.
# Use sleep() and join() to ensure both reports are completed.


# import random
# import datetime
# class BankAccount:

#     holderList = []

 

#     def classDEf(cls):
#         pass


#     def __init__(self,name,
#             accountNumber,
#             balance):
#         self.name = name
#         self.acccountNumber = accountNumber
#         self.__balance = balance
#         self.date  = datetime.date.today()

#     def __repr__(self):
#         return  f"{self.name} , {self.acccountNumber} , {self.__balance} , open date  {self.date} "

#     def getterBalance(self):
#         return self.__balance

#     def SetterBAlance(self,balance):
#         self.__balance = balance


# class SavingAccount(BankAccount) :

#     def __init__(self, name, accountNumber, balance):
#         super().__init__(name, accountNumber, balance)


#     def calculateInrest(self):
#         balance = 






# # for i in range(10):
# #     accountNumber = "2001"+ str(random.randint(1111,9999)) + ""

# #     print(accountNumber)



# b = BankAccount("aeedfe",322444444445,2342)
# b.holderList()

# for i in range(10):
#     name = input("enter account holder name : ")
#     accountNumber = "3456"+ str(random.randint(1111,9999))
#     balance = random.randint(11,100)

#     BankAccount.holderList.append(BankAccount(name=name,accountNumber=accountNumber,balance=balance))

# for i in BankAccount.holderList:
#     print(i)















# import threading
# import time

# def task1():
#     print("Task 1 started")
#     time.sleep(3)
#     print("Task 1 completed")

# def task2():
#     print("Task 2 started")
#     time.sleep(2)
#     print("Task 2 completed")

# t1 = threading.Thread(target=task1)
# t2 = threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Main program completed")


import asyncio




async def asyFun(fun):

    async def inner():
        print("inner")

        await asyncio.sleep(5)
        print(fun)

    return await inner()



async def main():

    await asyncio.gather(asyFun("sd"), asyFun("eer"))


asyncio.run(main())




class bak :

    def __init__(self):
        pass

    def delecator(self):
        print("delecator")


class acc :

    def __init__(self):
        self.bk = bak()


    def callDelecatorr(self):
        self.bk.delecator()




# main code 

ac = acc()

ac.callDelecatorr()
