# Marks = int(input("Enter marks: "))
# if Marks >=80 and Marks < 100:
#     print("Grade: A+")
# elif Marks >= 80 and Marks < 90:
#     print("Grade: A")
# elif Marks >= 70 and Marks < 80:
#     print("Grade: A-")
# elif Marks >= 60 and Marks < 70:
#     print("Grade: B")
# elif Marks >= 40 and Marks < 50:
#     print("Grade: C")
# elif Marks <40 and Marks ==0:
#     print("Grade: F")
# else:
#     print("Invalid marks entered. Please enter marks between 0 and 100.")

# num1 =input("Enter first number: " )
# Op = input("Enter operator: ")
# num2 =input("Enter second number: ")  

# if Op not in ['+', '-', '*', '/']:
#     print("Invalid operator. Please enter a valid operator (+, -, *, /, //, %, **).")
# else:
#     print("Result:", eval(num1 + Op + num2))

# Username = ("admin")
# Password = ("admin")

# Username_input = input("Enter username: ")
# Password_input = input("Enter password: ")

# if Username_input == Username and Password_input == Password:
#     print("Login successful!")
# else:
#     print("Invalid credentials.")


# 10.Ask for a person's age and calculate the ticket price using these rules:
# ○ Under 5 years: Free
# ○ 5–12 years: Tk 100
# ○ 13–59 years: Tk 200
# ○ 60 years and above: Tk 100
# Reject negative ages.


age = int(input("Enter your age: "))
if age < 5 and age == 0:
    print("Ticket Price: Free")
elif age < 12 and age >= 5:
    print("Ticket Price: Tk 100")
elif age < 60 and age >= 13: 
    print("Ticket Price: Tk 200")
elif age >= 60:
    print("Ticket Price: Tk 100")

elif age < 0:
   print("Reject negative ages.")
