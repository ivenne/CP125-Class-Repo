# Lab 03 Exercise 5: Race Overtake Detector

def login(PIN):
    for i in range (3):
        PIN = int(input("Enter PIN: "))
        if PIN == 1234:
            return "Access Granted"
        elif PIN != 1234:
            return "Wrong PIN"
    return "Account Locked"