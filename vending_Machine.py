students=[
                   {
                         "name" : "a",
                         "school" : "b"
                   },
                   {
                         "name" : "g",
                         "school" : "H"
                   }
            ]


def show(student):
    student_name=student["name"]

    school_name=student["school"]
    disp=f"am {student_name} from {school_name} school"
    print(disp)  
    
    
for student in students:
   show(student)

#display welcome  message  and Hot drink menu 
#let the user select  what he want using names
# do the function for each  selected dink using the users choices and show the price and let the user pay the money usin the emoji 💵 
#confim the payment and pour the selected drink and display a thankyou message
# and be ready to host the next customer 


Hot_drinks=[
 {"name": "Buna" , "price":3 ,"notes":"💵💵💵"},
 {"name": "Makiyato" , "price":2 ,"notes":"💵💵"},
]


user_selection="plase type  'Buna' for Buna,   'Makiyato' for Makiyato , type 'cancel' to stop ordering: "

def menu():
    print("enkuan dehena metu kemiketlut zerzerocchi memret yechilalu 😊")
    for hot_drink in Hot_drinks:
         name=hot_drink["name"]  
         price=hot_drink["price"]
         print(f"{name}---------------- {price} ETB")  
menu()

import time 

def BUNA():
    # print(f"Please pay {drink["price"]} ETB for your buna")
    buna_bill=input("payment:  ")
    for drink in Hot_drinks:
        if drink["name"]=="Buna" and drink["price"]==int(buna_bill):
             print("your buna is on process wait a sec...")
             time.sleep(3)
             print("☕")
             time.sleep(1)
             print("thank you for using our vending machine machine")
        elif drink["name"]=="Buna" and drink["price"]!= int(buna_bill):
            typed_payment=int(buna_bill) 
            if typed_payment > drink["price"]:
                  change=typed_payment-drink["price"]
                  print("your buna is on process wait a sec...")
                  time.sleep(2)
                  print("☕")
                  time.sleep(1)
                  print(f"thank you for using our vending machine machine you'r change is {change} ETB")
            elif typed_payment < drink["price"]:
                  left_payment =drink["price"]-typed_payment
                  print(f"you should add {left_payment} ETB  so that i can make you'r {drink['name']}")     
                  corrected_payment=input("pay here: ")
                  print  ("your buna is on process wait a sec...")
                  time.sleep(3) 
                  print("☕")
                  print(f"thank you for using our vending machine 🥰")
                  time.sleep(1)
                #   if int(corrected_payment)+left_payment == drink["price"]:
            else:
                print("please leave the machine! ")              
        # else:
        #   print("sorry we are unable to make you'r buna 😌 ")


def MAK():
     mak_bill=input("payment:  ")
     for drink in Hot_drinks:
        if drink["name"]=="Makiyato" and drink["price"]==int(mak_bill):
             print(f"your {drink['name']} is on process wait a sec...")
             time.sleep(1)
             print("🍵")
             time.sleep(1)
             print("thank you for using our vending machine machine") 
        elif drink["name"]=="Makiyato" and drink["price"]!= int(mak_bill):
            typed_payment=int(mak_bill) 
            if typed_payment > drink["price"]:
                  change=typed_payment-drink["price"]
                  print("your Makiyato is on process wait a sec...")
                  time.sleep(2)
                  print("🍵")
                  time.sleep(1)
                  print(f"thank you for using our vending machine machine you'r change is {change} ETB")
            elif typed_payment < drink["price"]:
                  left_payment =drink["price"]-typed_payment
                  print(f"you should add {left_payment} ETB  so that i can make you'r {drink['name']}")     
                  corrected_payment=input("pay here: ")
                  print("your buna is on process wait a sec...")
                  time.sleep(3) 
                  print("🍵")
                  print(f"thank you for using our vending machine 🥰")
                  time.sleep(1)
                #   if int(corrected_payment)+left_payment == drink["price"]:
            else:
                print("please leave the machine! ")               


user_input=input(user_selection)
choice=user_input.title()   
while user_input != "cancel":
  if  choice=="Buna":
      BUNA()
  elif choice=="Makiyato":
      MAK()
  else:
      print("Please try again . ")


user_input=input(user_selection)