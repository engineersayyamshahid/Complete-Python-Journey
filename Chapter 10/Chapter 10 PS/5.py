# 5. Write a class Train which has methods to book a ticket, get status (no of seats) and get fare information of train running under Indian Railways.
from random import randint
class Train:
    
    def __init__(self, trainNo,fro,to):
        self.trainNo = trainNo
        self.fro = fro
        self.to = to
    
    def book(self):
        print(f"Ticket is booked in train no : {self.trainNo} from {self.fro} to {self.to}.")
    
    def getStatus(self):
        print(f"Train no {self.trainNo} is running on time.")
    
    def getFare(self):
        print(f"Ticket Fare in train no : {self.trainNo} from {self.fro} to {self.to} is {randint(222,5555)}.")
    

T1 = Train("AE01","Islamabad", "Lahore")
T1.book()
T1.getStatus()
T1.getFare()
T2 = Train("BE54","Karachi", "Rawalpindi")
T2.getFare()