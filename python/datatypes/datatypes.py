#1)
name = "Rezwan"
age = 20
course = "Python Programing"

print("Name:", name)
print("Data type:", type(name))

print("Age:", age)
print("Data type:", type(age))

print("Course:", course)
print("Data type:", type(course))

#2)
product_name = "IDK"
price = 1000
quantity = 2

print("Product Name:", product_name)
print("Price:", price)
print("Quantity:", quantity)


#3)
number = 10
decimal = 3.14
text = "Goodmorning"
is_something = True

print(number, type(number))
print(decimal, type(decimal))
print(text, type(text))
print(is_something, type(is_something))

#4)

#variable balance = 1000. Add 500, subtract 200, and multiply the remaining balance by 2.

balance = 1000
print("Balance=", balance)

balance = balance + 500
print("Balance + 500 =", balance)

balance = balance - 200
print("Balance - 200 =", balance)

balance = balance * 2
print("Balance * 2 =", balance)



#5)

num1 = (input("Enter first number: "))
num2 = (input("Enter second number: "))

print("As string:", num1 + num2)
print("As integer:", int(num1) + int(num2))

#6)

Product_price = float(input("Enter product price: "))
tax = Product_price * 0.15
total_price = Product_price + tax
print("tax(15%):", tax)
print("Total price with tax:", total_price)

#7)
Value = "250"

print(float(Value), "as float:", type(float(Value)))
print(int(Value), "as integer:", type(int(Value)))

#8)

#results: 0, 1, '', 'Python',

print(bool(0)," 0 is False")
print(bool(1)," 1 is True")
print(bool('')," empty string is False")
print(bool("Python")," 'Python' string is True")
print(bool(None)," Nonetype is False")

#9)

age = int(input("Enter your age: "))
monthly_income = float(input("Enter your monthly income: "))

annual_income = monthly_income * 12

print("Age:", age)
print("Monthly income:", monthly_income)
print("Annual income:", annual_income)
