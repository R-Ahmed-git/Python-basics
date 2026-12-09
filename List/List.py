#1)

languages = ["Python", "Java", "C", "C++", "JavaScript"]

print("Complete list:", languages)
print("First element:", languages[0])
print("Last element:", languages[-1])
print("Second element:", languages[1])
print("Fourth element:", languages[3])
print("Length:", len(languages))

#2)

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print("First four:", numbers[:4])
print("Last three:", numbers[-3:])
print("Index 2 to 5:", numbers[2:6])
print("Reverse:", numbers[::-1])

#3)

fruits = ["Apple", "Banana", "Cherry", "Grape", "Mango"]

fruits[1] = "Mango"
fruits.append("Orange")
fruits.insert(1, "Pineapple")
fruits.remove("Apple")

print("Final list:", fruits)

#4)

numbers = [15, 25, 35, 45, 55]

numbers.append(65)
numbers.extend([75, 85])
numbers.pop()

print("List:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

#5)

numbers = [10, 20, 30, 20, 40, 20, 50]

print("Count of 20:", numbers.count(20))
print("Index of 40:", numbers.index(40))
print("60 exists:", 60 in numbers)
print("30 exists:", 30 in numbers)

#6)

numbers = [45, 12, 78, 23, 56, 9]
original = numbers.copy()

numbers.sort()
print("Ascending:", numbers)

numbers.sort(reverse=True)
print("Descending:", numbers)

original.reverse()
print("Reversed copy:", original)

#7)

list1 = [10, 20, 30]
list2 = [40, 50, 60]

combined = list1 + list2

print("Combined:", combined)
print("list1 repeated:", list1 * 3)
print("50 exists:", 50 in combined)
print("Middle four:", combined[1:5])

#8)

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

unique = list(set(numbers))
print("Unique values:", unique)

#9)

marks = [85, 90, 78, 92, 88]

print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))
print("Total marks:", sum(marks))
print("Average mark:", sum(marks) / len(marks))
print("Contains 100:", 100 in marks)

#10)

data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

print("Element 20:", data[0][1])
print("Element 50:", data[1][1])
print("Element 90:", data[2][2])
print("Second row:", data[1])
print("First column:", [data[0][0], data[1][0], data[2][0]])



#11)

countries = ("Bangladesh", "India", "Nepal", "Bhutan", "Pakistan")

print("First element:", countries[0])
print("Last element:", countries[-1])
print("First three:", countries[:3])
print("Length:", len(countries))

#12)

numbers = (10, 20, 30, 20, 40, 20, 50)

print("Count of 20:", numbers.count(20))
print("Index of 40:", numbers.index(40))
print("60 exists:", 60 in numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

#13)

t1 = (1, 2, 3)
t2 = (4, 5, 6)

combined = t1 + t2

print("Combined:", combined)
print("t1 repeated:", t1 * 2)
print("Last four:", combined[-4:])

#14)

student = ("Rahim", 22, "CSE", 3.75)

name, age, department, cgpa = student

print("Name:", name)
print("Age:", age)
print("Department:", department)
print("CGPA:", cgpa)

#15)

numbers = (10, 20, 30, 40, 50)

numbers_list = list(numbers)
numbers_list[2] = 35
numbers = tuple(numbers_list)

print("Final tuple:", numbers)

#16)

a = 10
b = 20

a, b = b, a

print("a:", a)
print("b:", b)

#17)

data = (("Rahim", 80), ("Karim", 90), ("Sakib", 85))

print("Rahim's marks:", data[0][1])
print("Karim's marks:", data[1][1])
print("Sakib's name:", data[2][0])
print("Second inner tuple:", data[1])

#18)

numbers = [10, 20, 30, 40, 50]

print("Before:", type(numbers))
numbers_tuple = tuple(numbers)
print("As tuple:", numbers_tuple, type(numbers_tuple))

numbers_list = list(numbers_tuple)
print("As list:", numbers_list, type(numbers_list))



#19)

student = {"name": "Rahim", "age": 21, "department": "CSE", "cgpa": 3.75}

print("Name:", student["name"])
print("Age:", student["age"])
print("Department:", student["department"])
print("CGPA:", student["cgpa"])

#20)

student = {"name": "Rahim", "age": 21, "department": "CSE"}

student["cgpa"] = 3.75
student["age"] = 22
student["department"] = "AI"
del student["cgpa"]

print("Final dictionary:", student)

#21)

student = {"name": "Karim", "age": 23, "department": "EEE"}

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("CGPA:", student.get("cgpa", "Not available"))

#22)

products = {"Laptop": 55000, "Mouse": 1200, "Keyboard": 2500, "Monitor": 18000, "Pen": 50}

if "Laptop" in products:
    print("Laptop price:", products["Laptop"])
else:
    print("Product not found")

#23)

dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

merged = dict1 | dict2
merged["e"] = 50

print("Final dictionary:", merged)

#24)

students = {
    "student1": {"name": "Rahim", "marks": 85},
    "student2": {"name": "Karim", "marks": 90},
    "student3": {"name": "Sakib", "marks": 78}
}

print("Rahim's marks:", students["student1"]["marks"])
print("Karim's name:", students["student2"]["name"])
print("Sakib's marks:", students["student3"]["marks"])
print("All info of student2:", students["student2"])

#25)

keys = ["name", "age", "department"]
values = ["Rahim", 22, "CSE"]

student = dict(zip(keys, values))

print("Dictionary:", student)

#26)

prices = {"pen": 100, "book": 250, "bag": 500}

prices["pen"] = prices["pen"] + prices["pen"] * 10 / 100
prices["book"] = prices["book"] + prices["book"] * 10 / 100
prices["bag"] = prices["bag"] + prices["bag"] * 10 / 100

print("Updated prices:", prices)



#27)

numbers = set([10, 20, 30, 20, 40, 10, 50])

print("Set:", numbers)
print("Length:", len(numbers))

#28)

numbers = {10, 20, 30, 40, 50}

numbers.add(60)
numbers.update([70])
numbers.remove(30)
numbers.discard(100)

print("Final set:", numbers)

#29)

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Union:", A | B)
print("Intersection:", A & B)
print("A - B:", A - B)
print("B - A:", B - A)

#30)

names = ["Rahim", "Karim", "Rahim", "Sakib", "Karim", "Nila"]

unique_names = list(set(names))

print("Unique names:", unique_names)

