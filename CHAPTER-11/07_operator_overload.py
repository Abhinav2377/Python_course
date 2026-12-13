class Number:
    def __init__(self,n):
        self.n = n

    def __add__(self,num): #operators add 
        return self.n + num.n

p = Number(1)            
m = Number(2)

print(p + m)