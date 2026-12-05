#1)

for i in range(1, 21):
    print(i, end=" ")
print()

#2)

for i in range(1, 51):
    if i % 2 == 0:
        print(i, end=" ")
print()

#3)

for i in range(1, 31):
    if i % 2 != 0:
        print(i, end=" ")
print()

#4)

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#5)

total = 0
for i in range(1, 101):
    total += i

print("Sum:", total)

#6)

for i in range(20, 0, -1):
    print(i, end=" ")
print()

#7)

for i in range(1, 16):
    print(i * i, end=" ")
print()

#8)

text = input("Enter a string: ")

for char in text:
    print(char)

#9)

total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total += i

print("Sum of even numbers:", total)

#10)

num = int(input("Enter a positive integer: "))

factorial = 1
for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)

#11)

text = input("Enter a string: ")
vowels = "aeiou"

count = 0
for char in text.lower():
    if char in vowels:
        count += 1

print("Vowels:", count)

#12)

text = input("Enter a string: ")
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print("Reversed:", reversed_text)

#13)

numbers = [12, 45, 7, 89, 34, 67, 23]

largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print("Largest:", largest)

#14)

numbers = [10, -5, 0, 25, -12, 8, 0, -3, 15]

positive = 0
negative = 0
zeros = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zeros += 1

print("Positive:", positive)
print("Negative:", negative)
print("Zeros:", zeros)

#15)

numbers = [10, 20, 30, 40, 50]

total = 0
for num in numbers:
    total += num

average = total / len(numbers)
print("Average:", average)

#16)

text = input("Enter a string: ")
char = input("Enter a character: ")

count = 0
for c in text:
    if c == char:
        count += 1

print("Count:", count)

#17)

num = int(input("Enter a positive integer: "))

count = 0
for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime number")
else:
    print("Not a prime number")

#18)

for num in range(1, 101):
    count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1
    if count == 2:
        print(num, end=" ")
print()

#19)

n = int(input("Enter n: "))

a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
print()

#20)

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = []
for num in list1:
    if num in list2:
        common.append(num)

print("Common elements:", common)

#21)

n = int(input("Enter n: "))

for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()

#22)

n = int(input("Enter n: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

#23)

numbers = [10, 20, 30, 20, 40, 10, 50, 30]

duplicates = []
for num in numbers:
    if numbers.count(num) > 1:
        if num not in duplicates:
            duplicates.append(num)

print("Duplicate elements:", duplicates)

#24)

num = int(input("Enter a positive integer: "))

total = 0
for digit in str(num):
    total += int(digit)

print("Sum of digits:", total)
