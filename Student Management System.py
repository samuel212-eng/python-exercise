from validation import validate_email,validate_phone
# variables and data types
from random import sample
def calculate_bonus(marks):
    return marks * 0.1

def calculate_grade(marks):
    if 80 <= marks >= 100:
        print("A")
    elif 70 <= marks >= 79:
        print("B")
    elif 60 <= marks >= 69:
        print("C")
    elif 50 <= marks >= 59:
        print("D")
    else:
        print("Fail")

class Student:
    def __init__(self,name,age,marks,email,phone):
        self.name = name
        self.age = age
        self.__marks = marks
        self.email = email
        self.phone = phone

    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if marks >= 0:
            self.__marks = marks

    def calculate_fees(self):
        return 100000

class RegularStudent(Student):
    def calculate_fees(self):
        return 100000
class ScholarshipStudent(Student):
    def calculate_fees(self):
        return 50000



students = []
for i in range(3):
    print(f"\nEnter details for students {i+1}")

    try:
        name :str = (input("Enter your name : "))
        print(name)
        print(type(name))
        age = int(input("Enter your age : "))
        print(age)
        print(type(age))
        marks = float(input("Enter your marks : "))
        print(marks)
        print(type(marks))

        email = input("Enter your email : ")
        print(email)
        print(type(email))
        if not validate_email(email):
            raise ValueError("Invalid Email format")
        phone = input("Enter your phone number: ")
        print(phone)
        print(type(phone))
        if not validate_phone(phone):
            raise ValueError("Invalid phone number format")

        student = RegularStudent(name,age,marks,email,phone)
        students.append(student)

        bonus = calculate_bonus(marks)
        total_marks = marks + bonus
        calculate_grade(total_marks)

    except ValueError as e:
        print("Error",e)
    except ZeroDivisionError as e:
        print("Division by Zero error")
print("\nProgram finished successfully ")