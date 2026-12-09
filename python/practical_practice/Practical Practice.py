#1)

# Electricity Bill Calculator
# Units 1-100 = 5, 101-200 = 7, 201-300 = 8, above 300 = 10 (progressive)
# Add fixed service charge of 100. Show name, units and total bill.

def calculate_bill(units):
    Bill = 0
    if units <= 100:
        Bill = units * 5
    elif units <= 200:
        Bill = 100 * 5 + (units - 100) * 7
    elif units <= 300:
        Bill = 100 * 5 + 100 * 7 + (units - 200) * 8
    else:
        Bill = 100 * 5 + 100 * 7 + 100 * 8 + (units - 300) * 10
    return Bill

Name = input("Enter customer name: ")
Unit = int(input("Enter consumed units: "))

if Unit <= 0:
    print("Invalid units")
else:
    Total = calculate_bill(Unit) + 100
    print("Customer Name:", Name)
    print("Units Consumed:", Unit)
    print("Total Bill:", Total)


#2)

# Online Shopping Discount System
# below 1000 = no discount, 1000-4999 = 5%, 5000-9999 = 10%, 10000+ = 15%
# delivery 100 if amount after discount is below 3000, else free

def Shopping(purchase):
    Discount = 0
    if purchase < 1000:
        Discount = 0
    elif purchase >= 1000 and purchase <= 4999:
        Discount = 0.05
    elif purchase >= 5000 and purchase <= 9999:
        Discount = 0.10
    elif purchase >= 10000:
        Discount = 0.15
    else:
        Discount = 0

    Total_discount = purchase - (purchase * Discount)

    if Total_discount < 3000:
        Delivery = 100
    else:
        Delivery = 0

    Total = Total_discount + Delivery
    return Total

Purchase = int(input("Enter purchase amount: "))
print("Final Payable Amount:", Shopping(Purchase))


#3)

# ATM Transaction System
# start balance 20000, menu: check balance, deposit, withdraw, exit
# withdrawal cannot exceed balance, deposits and withdrawals must be positive

def atm():
    balance = 20000
    running = True
    while running == True:
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance:", balance)
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            if amount <= 0:
                print("Invalid amount")
            else:
                balance += amount
                print("Deposit successful. New balance:", balance)
        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Invalid amount")
            elif amount > balance:
                print("Not enough money")
            else:
                balance -= amount
                print("Withdrawal successful. New balance:", balance)
        elif choice == "4":
            print("Thank you, goodbye")
            running = False
        else:
            print("Invalid choice")

atm()


#4)

# Employee Attendance Analyzer
# take name, take P/A for 7 days, find present, absent, percentage
# bonus if attendance is at least 90%

def attendance_analyzer():
    name = input("Enter employee name: ")
    present = 0
    absent = 0

    for day in range(1, 8):
        status = input("Day " + str(day) + " (P/A): ")
        if status == "P" or status == "p":
            present += 1
        elif status == "A" or status == "a":
            absent += 1
        else:
            print("Invalid input, counted as absent")
            absent += 1

    percentage = (present / 7) * 100

    print("Employee Name:", name)
    print("Present Days:", present)
    print("Absent Days:", absent)
    print("Attendance Percentage:", percentage)

    if percentage >= 90:
        print("Qualifies for monthly attendance bonus")
    else:
        print("Does not qualify for monthly attendance bonus")

attendance_analyzer()


#5)

# Restaurant Order Management
# menu: Burger 250, Pizza 500, Pasta 300, Coffee 120, Sandwich 180
# select multiple items with quantity, 10% discount if subtotal > 1000
# add 5% VAT on discounted subtotal, show itemized final bill

menu = {"Burger": 250, "Pizza": 500, "Pasta": 300, "Coffee": 120, "Sandwich": 180}

def display_menu():
    print("MENU")
    for item in menu:
        print(item, "-", menu[item])

def take_order():
    order = {}
    ordering = True
    while ordering == True:
        item = input("Enter item name (type done to finish): ")
        if item == "done":
            ordering = False
        elif item in menu:
            qty = int(input("Enter quantity: "))
            if item in order:
                order[item] += qty
            else:
                order[item] = qty
        else:
            print("This item is not on the menu")
    return order

def calculate_order_bill(order):
    subtotal = 0
    for item in order:
        subtotal += menu[item] * order[item]

    if subtotal > 1000:
        discount = subtotal * 0.10
    else:
        discount = 0

    after_discount = subtotal - discount
    vat = after_discount * 0.05
    total = after_discount + vat
    return subtotal, discount, vat, total

display_menu()
order = take_order()
subtotal, discount, vat, total = calculate_order_bill(order)

print("FINAL BILL")
for item in order:
    print(item, "x", order[item], "=", menu[item] * order[item])
print("Subtotal:", subtotal)
print("Discount:", discount)
print("VAT (5%):", vat)
print("Total Payable:", total)


#6)

# Library Management System
# each book has ID, title, author, availability
# methods: add book, display books, borrow book, return book

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.availability = True

    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.availability)

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.book_id] = book
        print(book.title, "added to library")

    def display_books(self):
        for book_id in self.books:
            self.books[book_id].display()

    def borrow_book(self, book_id):
        if book_id in self.books:
            book = self.books[book_id]
            if book.availability == True:
                book.availability = False
                print(book.title, "borrowed successfully")
            else:
                print("This book is already borrowed")
        else:
            print("Book not found")

    def return_book(self, book_id):
        if book_id in self.books:
            book = self.books[book_id]
            if book.availability == False:
                book.availability = True
                print(book.title, "returned successfully")
            else:
                print("This book was not borrowed")
        else:
            print("Book not found")

book1 = Book(1, "Python Basics", "Rahim")
book2 = Book(2, "OOP in Python", "Sadia")
book3 = Book(3, "Data Structures", "Karim")
book4 = Book(4, "Clean Code", "Jamal")
book5 = Book(5, "Learn C", "Nusrat")

library = Library()
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

library.display_books()

library.borrow_book(1)
library.borrow_book(1)
library.return_book(1)
library.return_book(2)


#7)

# Employee Payroll System
# attributes: id, name, basic salary, allowance, deduction
# Gross = Basic + Allowance, Net = Gross - Deduction
# create 3 employees, find the one with the highest net salary

class Employee:
    def __init__(self, employee_id, name, basic_salary, allowance, deduction):
        self.employee_id = employee_id
        self.name = name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction

    def calculate_gross_salary(self):
        gross = self.basic_salary + self.allowance
        return gross

    def calculate_net_salary(self):
        net = self.calculate_gross_salary() - self.deduction
        return net

    def display_details(self):
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.name)
        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.allowance)
        print("Deduction:", self.deduction)
        print("Gross Salary:", self.calculate_gross_salary())
        print("Net Salary:", self.calculate_net_salary())

employee1 = Employee(101, "Rahim", 30000, 5000, 2000)
employee2 = Employee(102, "Karim", 40000, 6000, 3000)
employee3 = Employee(103, "Sadia", 35000, 4000, 2500)

employee1.display_details()
employee2.display_details()
employee3.display_details()

highest = employee1
if employee2.calculate_net_salary() > highest.calculate_net_salary():
    highest = employee2
if employee3.calculate_net_salary() > highest.calculate_net_salary():
    highest = employee3
print("Highest Net Salary Employee:", highest.name)
print("Net Salary:", highest.calculate_net_salary())



#8)

# Inventory Management System
# add products, update quantity, search by id, display all
# find products with fewer than 5 units, calculate total inventory value

products = {}

def add_product(product_id, name, price, quantity):
    products[product_id] = {"name": name, "price": price, "quantity": quantity}

def update_quantity(product_id, quantity):
    if product_id in products:
        products[product_id]["quantity"] = quantity
        print("Quantity updated")
    else:
        print("Product not found")

def search_product(product_id):
    if product_id in products:
        print("Product ID:", product_id)
        print("Name:", products[product_id]["name"])
        print("Price:", products[product_id]["price"])
        print("Quantity:", products[product_id]["quantity"])
    else:
        print("Product not found")

def display_all():
    for product_id in products:
        print("Product ID:", product_id)
        print("Name:", products[product_id]["name"])
        print("Price:", products[product_id]["price"])
        print("Quantity:", products[product_id]["quantity"])

def low_stock():
    print("Products with fewer than 5 units:")
    for product_id in products:
        if products[product_id]["quantity"] < 5:
            print(products[product_id]["name"], "-", products[product_id]["quantity"])

def total_inventory_value():
    total = 0
    for product_id in products:
        total += products[product_id]["price"] * products[product_id]["quantity"]
    return total

add_product(1, "Pen", 10, 50)
add_product(2, "Notebook", 60, 3)
add_product(3, "Pencil", 5, 100)
add_product(4, "Eraser", 8, 2)

display_all()
search_product(2)
update_quantity(1, 40)
low_stock()
print("Total Inventory Value:", total_inventory_value())

