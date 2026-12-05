#1)

sentence = input("Enter a sentence: ")

spaces = 0
for char in sentence:
    if char == " ":
        spaces += 1

print("Length:", len(sentence))
print("First character:", sentence[0])
print("Last character:", sentence[-1])
print("Number of spaces:", spaces)

#2)

text = input("Enter a string: ")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title case:", text.title())
print("Capitalized:", text.capitalize())

#3)

text = input("Enter a string: ")

print("Reversed:", text[::-1])

#4)

def is_palindrome(word):
    if word == word[::-1]:
        return "Palindrome"
    else:
        return "Not palindrome"

print(is_palindrome(input("Enter a word: ")))

#5)

sentence = input("Enter a sentence: ")

print(sentence.replace("Python", "Programming"))

#6)

name = input("Enter your full name: ")

username = name.strip().lower().replace(" ", "_")
print("Username:", username)

#7)

string = input("Enter a string: ")
char = input("Enter a character: ")

count = 0
for c in string.lower():
    if c == char.lower():
        count += 1

print("Count:", count)



#8)

num = int(input("Enter an integer: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

#9)

num = int(input("Enter an integer: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

#10)

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#11)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print("Largest:", num1)
elif num2 >= num1 and num2 >= num3:
    print("Largest:", num2)
else:
    print("Largest:", num3)

#12)

marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 80:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: A-")
elif marks >= 50:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: F")

#13)

year = int(input("Enter a year: "))

if year % 400 == 0:
    print(year, "is a leap year")
elif year % 100 == 0:
    print(year, "is not a leap year")
elif year % 4 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

#14)

num1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 == 0:
        print("Error: division by zero")
    else:
        print("Result:", num1 / num2)
else:
    print("Error: invalid operator")

#15)

Username = "admin"
Password = "admin"

Username_input = input("Enter username: ")
Password_input = input("Enter password: ")

if Username_input == Username and Password_input == Password:
    print("Login successful")
else:
    print("Invalid credentials")

#16)

a = float(input("Enter side 1: "))
b = float(input("Enter side 2: "))
c = float(input("Enter side 3: "))

if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("These sides cannot form a triangle")

#17)

age = int(input("Enter your age: "))

if age < 0:
    print("Reject negative ages.")
elif age < 5:
    print("Ticket Price: Free")
elif age <= 12:
    print("Ticket Price: Tk 100")
elif age <= 59:
    print("Ticket Price: Tk 200")
else:
    print("Ticket Price: Tk 100")



#18)

name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
language = input("Enter your favorite programming language: ")

print("Name:", name)
print("Age:", age)
print("City:", city)
print("Favorite Programming Language:", language)

#19)

Length = float(input("Enter length: "))
Width = float(input("Enter width: "))

Area = Length * Width
perimeter = 2 * (Length + Width)

print("Area of rectangle:", Area)
print("Perimeter of rectangle:", perimeter)



#20)

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

print("As string:", num1 + num2)
print("As integer:", int(num1) + int(num2))

#21)

price = float(input("Enter product price: "))

tax = price * 0.15
final_price = price + tax

print("Tax (15%):", tax)
print("Final price:", final_price)

#22)

value = "250"

print("As integer:", int(value), type(int(value)))
print("As float:", float(value), type(float(value)))

#23)

print("0:", bool(0))
print("1:", bool(1))
print("empty string:", bool(""))
print("Python:", bool("Python"))
print("None:", bool(None))


#24)

age = input("Enter your age: ")
monthly_income = input("Enter your monthly income: ")

age = int(age)
monthly_income = float(monthly_income)
annual_income = monthly_income * 12

print("Age:", age)
print("Monthly income:", monthly_income)
print("Annual income:", annual_income)
