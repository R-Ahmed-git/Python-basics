#1)
price = float(input("Item price: "))
quantity = int(input("Quantity purchased: "))

totalbill = price * quantity

print("Total Bill:", totalbill)

#2)

num1 = float(input("First number: "))
num2 = float(input("Second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Division:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Remainder:", num1 % num2)
print("Exponentiation:", num1 ** num2)

#3)

sub1 = float(input("Enter marks for sub 1: "))
sub2 = float(input("Enter marks for sub 2: "))
sub3 = float(input("Enter marks for sub 3: "))

total = sub1 + sub2 + sub3
avg = total / 3

print("Total Marks:", total)
print("Avg Marks:", avg)


#4)
total_amount = float(input("Enter total purchase amount: "))

Discount = total_amount * 10 / 100
Final = total_amount - Discount

print("Original Amount:", total_amount)
print("Discount:", Discount)
print("Final:", Final)



#5)

name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
language = input("Enter your favorite programming language: ")

print("Name:", name)
print("Age:", age)
print("City:", city)
print("Favorite Programming Language:", language)

#6)

Length = float(input("Enter length: "))
Width = float(input("Enter width: "))
Area = Length * Width
perimeter = 2 * (Length + Width)

print("Area of rectangle:", Area)
print("Perimeter of rectangle:", perimeter)
