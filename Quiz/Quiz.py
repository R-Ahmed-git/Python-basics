#1) Electricity bill
#the first 100 units, the cost is 5 BDT per unit. For the next 100 units, the cost is 7 BDT per unit. For units 200, the cost is 10 BDT per unit.

units = int(input("Enter units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10
print("Electricity bill:", bill)

 #2) Second largest number
numbers = [12, 45, 7, 89, 23, 89, 56, 3, 67, 34]

largest = numbers[0]
second = numbers[0]

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second largest:", second)



#3) Prime number

def is_prime(num):
    if num <= 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

print(is_prime(11))
print(is_prime(20))

def all_prime(x , y):
    for n in range(x, y + 1):
        if is_prime(n):
            print(n)
        
        
all_prime(1, 30)

all_prime(50, 60)

#4)Student DICT , display over 50 , avg mark ,highest mark

students = {"Rahim": 50 , "Karim": 45, "SIR": 90, "PLS": 85, "PASS": 72}

for name in students:
    if students[name] > 50:
        print(name, ";" , students[name])

Avg = 0
for name in students:
    Avg = Avg + students[name]
Avg = Avg / len(students)
print("Average mark:", Avg)


Highest_mark = 0
Highest = ""
for name in students:
    if students[name] > Highest_mark:
        Highest_mark = students[name]
        Highest = name
print("Highest mark: ", Highest, "=", Highest_mark)

#5) Word counter 
Sentence = input("Enter a sentence: ")
words = Sentence.split()
counts = {}
for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1
for word in counts:
    print(word, ":", counts[word])

#6) Inventory 
#Product class with name, price, and quantity.
#method get_total() for available 
products = []
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity

    def display(self):
        print("Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total:", self.total())

p1 = Product("Pen", 10, 5)
p2 = Product("Book", 50, 3)
p3 = Product("Bag", 500, 2)



p1.display()
p2.display()
p3.display()
p1.total()
p2.total()


#7)Vehicle Management System, OOP
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.on = False

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

    def Car_on(self):
        if self.on == True:
            print(self.brand, self.model, "is already started")
        else:
            self.on = True
            print(self.brand, self.model, "is starting")



car1 = Vehicle("Toyota", "Rush", 2013)
car1.Car_on()
car1.Car_on()
car1.display()
    

    



