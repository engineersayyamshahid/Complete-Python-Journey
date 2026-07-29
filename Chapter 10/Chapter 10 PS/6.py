# 6. Can you change the slf-parameter inside a class to something else (say "harry"). Try changing slf to "slf" or "harry" and see the effects.

# No, its can effected. when we use the slf in parameter you must use it into body also same as slf.


from random import randint
class Train:
    
    def __init__(slf, trainNo,fro,to):
        slf.trainNo = trainNo
        slf.fro = fro
        slf.to = to
    
    def book(slf):
        print(f"Ticket is booked in train no : {slf.trainNo} from {slf.fro} to {slf.to}.")
    
    def getStatus(slf):
        print(f"Train no {slf.trainNo} is running on time.")
    
    def getFare(slf):
        print(f"Ticket Fare in train no : {slf.trainNo} from {slf.fro} to {slf.to} is {randint(222,5555)}.")
    

T1 = Train("AE01","Islamabad", "Lahore")
T1.book()
T1.getStatus()
T1.getFare()
T2 = Train("BE54","Karachi", "Rawalpindi")
T2.getFare()
