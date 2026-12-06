class Student:
    print("Hi")
    def __init__(self, height = 160, age = 12, email = "ali@example.com", fin_code = "1AB2C3D"):
        self.height = height
        self.age = age
        self.email = email
        self.fin_code = fin_code
        print("I am alive!")

Nick = Student()
Kate = Student(height = 170, age = 13, email = "raul@example.com", fin_code = "4RO5T6Y")
print(Nick.height, Nick.age, Nick.email, Nick.fin_code)
print(Kate.height, Kate.age, Kate.email, Kate.fin_code)


