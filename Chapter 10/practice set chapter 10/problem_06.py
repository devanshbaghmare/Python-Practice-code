#Can you change the self-parameter inside a class to something else (say “harry”)? Try
# changing self to “slf” or “harry” and see the effects
from random import randint
class Train:

    def __init__(slf,train_no):
        slf.train_no = train_no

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

