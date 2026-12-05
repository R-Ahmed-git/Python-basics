#1)

class Student:
    def __init__(self, student_name, student_id, department, cgpa):
        self.student_name = student_name
        self.student_id = student_id
        self.department = department
        self.cgpa = cgpa

    def display(self):
        print("Student Name:", self.student_name)
        print("Student ID:", self.student_id)
        print("Department:", self.department)
        print("CGPA:", self.cgpa)


student1 = Student("www", 1, "CS", 3.5)
student2 = Student("ddd", 2, "SE", 3.75)
student3 = Student("sss", 3, "IT", 3.2)

student1.display()
student2.display()
student3.display()


#2)

class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
        else:
            self.balance += amount
            print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Not enough balance.")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def check_balance(self):
        print("Balance:", self.balance)


account = BankAccount("www", 1, 1000)

print("Account Holder:", account.account_holder)
print("Account Number:", account.account_number)
account.check_balance()

account.deposit(500)
account.withdraw(300)
account.withdraw(5000)
account.deposit(-100)
account.withdraw(-50)

print("Final Balance:")
account.check_balance()


#3)

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        area = self.length * self.width
        return area

    def calculate_perimeter(self):
        perimeter = 2 * (self.length + self.width)
        return perimeter

    def display_details(self):
        print("Length:", self.length)
        print("Width:", self.width)
        print("Area:", self.calculate_area())
        print("Perimeter:", self.calculate_perimeter())


rectangle1 = Rectangle(5, 3)
rectangle2 = Rectangle(10, 4)
rectangle3 = Rectangle(7, 7)

rectangle1.display_details()
rectangle2.display_details()
rectangle3.display_details()


#4)

class Employee:
    def __init__(self, employee_name, employee_id, salary, designation):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
        self.designation = designation

    def display_details(self):
        print("Employee Name:", self.employee_name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)
        print("Designation:", self.designation)

    def calculate_annual_salary(self):
        annual_salary = self.salary * 12
        return annual_salary

    def apply_increment(self, percentage):
        increase = self.salary * percentage / 100
        self.salary += increase
        print("Increment Applied:", percentage, "%")


employee = Employee("www", 1, 5000, "SE")

employee.display_details()
print("Annual Salary:", employee.calculate_annual_salary())

employee.apply_increment(10)
employee.display_details()
print("Annual Salary:", employee.calculate_annual_salary())


#5)

class Wallet:
    def __init__(self, balance):
        self.__balance = balance

    def add_money(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        else:
            self.__balance += amount
            print("Money Added:", amount)

    def spend_money(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__balance:
            print("Not enough money.")
        else:
            self.__balance -= amount
            print("Money Spent:", amount)

    def display_balance(self):
        print("Wallet Balance:", self.__balance)


wallet = Wallet(500)

wallet.display_balance()
wallet.add_money(250)
wallet.spend_money(100)
wallet.spend_money(1000)
wallet.add_money(-20)
wallet.display_balance()


#6)

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

    def start_engine(self):
        print(self.brand, self.model, "engine started.")


class Car(Vehicle):
    def __init__(self, brand, model, year, number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_doors = number_of_doors

    def open_doors(self):
        print(self.brand, self.model, "has", self.number_of_doors, "doors.")


class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type

    def ring_bell(self):
        print(self.brand, self.model, "is a", self.bike_type, "bike. Ring ring!")


class Truck(Vehicle):
    def __init__(self, brand, model, year, capacity_tons):
        super().__init__(brand, model, year)
        self.capacity_tons = capacity_tons

    def load_cargo(self):
        print(self.brand, self.model, "can carry", self.capacity_tons, "tons.")


car = Car("Toyota", "Corolla", 2022, 4)
bike = Bike("Honda", "CD 70", 2023, "motor")
truck = Truck("Volvo", "FH16", 2021, 20)

car.display_info()
car.start_engine()
car.open_doors()

bike.display_info()
bike.start_engine()
bike.ring_bell()

truck.display_info()
truck.start_engine()
truck.load_cargo()


#7)

class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Address:", self.address)


class Student(Person):
    def __init__(self, name, age, address, student_id, department):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.department = department

    def display_student(self):
        self.display()
        print("Student ID:", self.student_id)
        print("Department:", self.department)


class Teacher(Person):
    def __init__(self, name, age, address, employee_id, subject, salary):
        super().__init__(name, age, address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary

    def display_teacher(self):
        self.display()
        print("Employee ID:", self.employee_id)
        print("Subject:", self.subject)
        print("Salary:", self.salary)


student = Student("www", 20, "sss", 1, "CS")
teacher = Teacher("ddd", 40, "sss", 2, "CS", 80000)

student.display_student()
teacher.display_teacher()


# 8)

class Book:
    def __init__(self, title, author, ISBN):
        self.title = title
        self.author = author
        self.ISBN = ISBN
        self.availability = True

    def borrow_book(self):
        if self.availability == True:
            self.availability = False
            print("Book borrowed successfully.")
        else:
            print("This book is already borrowed.")

    def return_book(self):
        if self.availability == False:
            self.availability = True
            print("Book returned successfully.")
        else:
            print("This book is already available.")

    def display_book_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("ISBN:", self.ISBN)
        if self.availability == True:
            print("Availability: Available")
        else:
            print("Availability: Borrowed")


book = Book("www", "ddd", 1)
book2 = Book("222", "ddd", 1)

# book.display_book_info()
# book.borrow_book()
# book.display_book_info()
# book.borrow_book()
# book.return_book()
# book.display_book_info()
# book.return_book()

# book2.display_book_info()
# book2.borrow_book()
# book2.display_book_info()
# book2.borrow_book()
# book2.return_book()
# book2.display_book_info()
# book2.return_book()

book.borrow_book()
book2.display_book_info()
book.display_book_info()