# Programmer's Name: Ivenne 
# Problem Description: Creat function that accept correct PIN 


def login(PIN):
    PIN = input("Enter PIN: ")
    for i in range (2):
        if PIN != "1234":
           print("Wrong PIN")
           PIN = input("Enter PIN: ")
        if PIN == "1234":
            return "Access Granted"
    print("Account Locked") 
PIN = login(1234)