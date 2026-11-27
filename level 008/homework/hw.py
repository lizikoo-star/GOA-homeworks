#1
age=int(input("შეიყვანეთ თქვენი ასაკი: "))

if age>=18:
    print("თქვენ ხართ სრულწლოვანი")
if age<18:
    print("თქვენ ხართ არასრულწლოვანი")

#2
num1=10
num2=-1

if num1>0 and num2>0:
    print("ორივე რიცხვი დადებითია")
if num1<0 or num2<0:
    print("ორივე რიცხვი არაა დადებითი")


#3
number=float(input("შეიყვანეთ რიცხვი:"))

if number<10 or number>50:
    print("რიცხვი არის 10-ზე ნაკლები ან 50-ზე მეტი")
if number>=10 or number<=50:
    print("რიცხვი არის 10-სა და 50-ს შორის")


#4
username="lizi"
password=1234

if username=="lizi" and password==1234:
    print("თქვენ შეხვედით სისტემაში")
if username!="lizi" or password!=1234:
    print("პაროლი ან სახელი არასწორია")


#5
score=int(input("შეიყვანეთ გამოცდის ქულა:"))

if score>=50:
    print("გამოცდა ჩაბარებულია")
if score<50:
    print("გამოცდა ვერ ჩააბარეთ")


#6
num1=int(input("შეიყვანეთ პირველი რიცხვი:"))
num2=int(input("შეიყვანეთ მეორე რიცხვი:"))

if num1>num2:
    print("პირველი რიცხვი მეტია მეორეზე")
if num1<num2:
    print("პირვლი რიცხვი ნაკლებია მორეზე")
if num1==num2:
    print("პირველი რიცხვი მორის ტოლია")


#7
temperature=25

if temperature>20 and temperature<=30:
    print("ტემპერატურა არის 20-დან 30 გრადუსამდე(ჩათვლით)")
if temperature<20 or temperature>30:
    print("ტემპერატურა არაა ამ შუალედში")


#8
number=int(input("შეიყვანეთ რიცხვი:"))

if number%2==0 or number>100:
    print("რიცხვი ლუწია ან 100-ზე მეტია")
if number%2!=0 and number<=100:
    print("რიცხვი კენტია და არ არის 100-ზე მეტი")


#9
age=int(input("შიყვანეთ თქვენი ასაკი:"))
has_ticket = input("გაქვთ ბილეთი? (კი/არა): ")

if age >= 16 and has_ticket == "კი":
    print("შეგიძლიათ ღონისძიებაზე შესვლა")
if age < 16 or has_ticket != "კი":
    print("ღონისძიებაზე ვერ შეხვალთ")


#10
product_price=float(input("შეიყვანეთ პროდუქტის ფასი:"))
club_member=input("ხართ კლუბის წვრი? (კი/არა)")

if product_price>100 or club_member=="კი":
    print("თქვენ მიიღებთ ფასდაკლებას")
if product_price<=100 or club_member!="კი":
    print("თქვენ ვერ მიიღებთ ფასდაკლებას")