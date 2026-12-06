#1
number=int(input("შეიყვანეთ რიცხვი: "))

if number>0:
    print("Positive")
elif number<0:
    print("Negative")
else:
    print("Zero")



#2
age=int(input("შეიყვანეთ ასაკი: "))

if age>=0 and age<=12:
    print("Child")
elif age>=13 and age<=17:
    print("Teenager")
elif age>=18 and age<=60:
    print("Adult")
else:
    print("Senior")



#3
score=int(input("შეიყვანეთ თქვენი გამოცდის ქულა(0-100):"))

if score>=90:
    print("Excellent")
elif score>=70 and score<=89:
    print("Good")
elif score>=50 and score<=69:
    print("Average")
else:
    print("failed")



#4
num1=int(input("შეიყვანეთ პირველი რიცხვი: "))
num2=int(input("შეიყვანეთ მეორე რიცხვი: "))
if num1>num2:
    print("First is greater")
elif num1<num2:
    print("Second is greater")
else:
    print("Equal")



#5
temperature=int(input("შეიყვანეთ ტემპერატურა ცელსიუსებში: "))

if temperature>30:
    print("Hot")
elif temperature>=15 and temperature<=30:
    print("Warm")
elif temperature>=0 and temperature<=14:
    print("Cold")
else:
    print("Freezing")



#6
my_password="12345"
user_password=input("შეიყვანეთ თქვენი პაროლი: ")
if my_password==user_password:
    print("Correct Password")
elif len(user_password)>5:
    print("Wrong Password")
else:
    print("Password is too short")



#7
number=int(input("შეიყვანეთ რიცხვი: "))
if number%2==0 and number%5==0:
    print("Divisible by both")
elif number%2==0:
    print("Divisible by 2")
elif number%5==0:
    print("Divisible by 5")
else:
    print("Not divisible")



#8
day = input("შეიყვანეთ კვირის დღე ინგლისურად: ")

if day == "Monday":
    print("Start of the week")
elif day == "Friday":
    print("Almost Weekend")
elif day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")



#9
num1 = int(input("პირველი რიცხვი: "))
num2 = int(input("მეორე რიცხვი: "))
operator = input("ოპერატორი (+, -, *, /): ")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2!=0:
        print(num1 / num2)
    else:
        print("0-ზე გაყოფა არ შეიძლება")
else:
    print("Invalid Operator")



#10
age = int(input("შეიყვანეთ თქვენი ასაკი: "))
has_license = input("გაქვთ თუ არა მართვის მოწმობა? (yes/no): ")

if age >= 18 and has_license == "yes":
    print("You can drive")
elif age >= 18 and has_license == "no":
    print("You need a license")
else:
    print("You are too young")