# Write a Class ‘Trainʼ which has methods to book a ticket, get status (no of seats) and get
# fare information of train running under Indian Railways
from random import randint
class Train:

    def __init__(self,train_no):
        self.train_no = train_no

    def book(self,fro,to):
        print(f"Train ticket booked in train no : {self.train_no} from {fro} to {to}")

    def getstatus(self):
        print(f"Train no {self.train_no} is runing on time")

    def fare(self,fro,to):
        print(f"The Fare of train no : {self.train_no} from {fro} to {to} is ₹ {randint(222,5555)}/-")

d = Train(205814)
d.book("Balghat","Bhopal")
d.getstatus()
d.fare("Balghat","Bhopal")

