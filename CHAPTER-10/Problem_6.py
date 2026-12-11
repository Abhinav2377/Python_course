# Can you change the self-parameter inside a class to something else (say “harry”)? Try
# changing self to “slf” or “harry” and see the effects



from random import randint
class Train:

    def __init__(slf,trainNo): #slf
        slf.trainNo = trainNo
    
    def Book(harry,fro, to): # harry
        print(f"Ticket is booked in train no: {harry.trainNo} from {fro} to {to} ")

    def getStatus(self):
        print(f"Ticket no: {self.trainNo} is running on time")

    def getFare(self,fro,to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}")     

t = Train(12777)
t.Book("Pune","Mumbai")
t.getStatus()   
t.getFare("Pune","Mumbai")     

