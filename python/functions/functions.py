# 1)

def greet():
    print("Welcome to Python Programming!")

greet()

#2)

def greet_user(name):
    print("Hello,", name + "! Welcome to Python Programming!")

greet_user(input("Enter your name: "))

#3)

def add(a, b):
    return a + b
print(add(int(input("num1: ")), int(input("num2: "))))

#4)

def square(num):
    return num * num
print(square(int(input("Enter to square: "))))

#5)

def is_even(even):
    if even % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(is_even(int(input("Even or Odd: "))))

#6)

def find_max(a, b , c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
print(find_max(10, 20, 30))

#7)
#F = (C × 9/5) + 32

def celsius_to_fahrenheit(celsius):
    F = (celsius * 9/5) + 32
    return F
print(celsius_to_fahrenheit(float(input("celsius: "))))

#8)

def calculate_area(length, width):
    area = length * width
    return area

print(calculate_area(float(input("length: ")), float(input("width: "))))

#9)
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(int(input("factorial: "))))

#10)

def multiplication_table():
    for i in range(1, 11):
        for j in range(1, 11):
            print(i * j , end=" ")

multiplication_table()

#11) 
def is_prime(p):
    count = 0
    for i in range(1, p + 1):
        if p % i == 0:
            count += 1

    if count == 2:
        return "prime"
        
    else:
        return "not prime"

print(is_prime(20))
print(is_prime(13))

#12)

def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count

print(count_vowels("HELLO WOLRD"))

#13)

def sum_of_digits(*digits):
    sum_digit = 0
    for i in str(digits[0]):  
        sum_digit += int(i)
    return sum_digit

print(sum_of_digits(12345))

#14)
def pal(string):
    if string == string[::-1]:
        return "is palindrome"
    else:
        return "is not palindrome"

print(pal("something"))

#15)
def print_even_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(num, end=" ")

print_even_numbers(1, 20)

#16)
def calculate_sum(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total
print(calculate_sum(1, 2, 3, 4, 5))

#17)
def largest_number (numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest
print(largest_number([1, 2, 3, 4, 5]))

#18)
def remove_duplicates(*items):
    is_dublicate = []
    for item in items:
        if item not in is_dublicate:
            is_dublicate.append(item)
    return is_dublicate
        

print(remove_duplicates(1, 2, 3, 2, 4, 5, 1, 6))

#19)
def calculate_avg(*marks):
    avg = sum(marks) / len(marks)
    return avg
print(calculate_avg(80, 90, 70, 85, 95))

#20)
def count_words(sentence):
    wordsdict = {}
    words = sentence.split()
    for word in words:
        if word in wordsdict:
            wordsdict[word] += 1
        else:
            wordsdict[word] = 1
    return wordsdict
print(count_words("Hello world! Hello everyone. Welcome to the world of Python."))

#21)

def greetstudent(name="student"):
        name = input("Enter your name: ")
        if name == "":
            name = "student"
        print("Hello,", name )
greetstudent()

#22)
# SI =P×R×T/100 

def calculate_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest

print(calculate_interest(50,200,10))

#23)
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total
print(add_numbers(1, 2, 3, 4, 5))

#24)
def student_info(age,**kwargs):
        print("age:", age)
        for key, value in kwargs.items():
            print(key + ":", value)


student_info(age=20, name="Rezwan", roll=101, course="Python Programming")

#25)
square = lambda x, : x * x

print(square(4))

cube = lambda x, : x * x * x

print(cube(2))

even  = lambda x, : x % 2 == 0 

print(even(40))
print(even(3))

large = lambda x, y : x if x>y else y

print(large(40,20))

def palindrome(s):
    return s == s[::-1]

print(palindrome("racecar"))




