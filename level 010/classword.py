#1
age=int(input("შეიყვანეთ თქვენი ასაკი: "))
if age >=18:
    print("თქვენ ხართ სრულწლოვანი")
else:
    print("თქვენ არასრულწლოვანი ხართ")


#2
num1=float(input("შეიყვანეთ პირველი რიცხვი: "))
num2=float(input("შეიყვანეთ მეორე რიცხვი: "))
if num1>0 and num2>0:
    print("ორივე რიცხვი დადებითია")
else:
    print("ორივე რიცხვი არაა დადებითი")



#3
number= int(input("შეიყვანეთ რიცხვი:"))
if number>10 or number==5:
    print("რიცხვი 10-ზე მეტია ან 5-ის ტოლია")



#4
my_password="1234"
password=input("შეიყვანეთ პაროლი:")
if password==my_password:
    print("access granted")
else:
    print("access denied")


    
#5
age=int(input("შეიყვანეთ ასაკი:"))
student=input("ხართ მოსწავლის ბარათის მფლობელი?")
if age <18 and student=="კი":
    print("თქვენ გეკუთვნით ფასდაკლება")
else:
    print("თქვენ არ გეკუთვნით ფასდაკლება")