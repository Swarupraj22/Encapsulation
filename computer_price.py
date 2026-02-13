class Computer:
    def __init__(self):
        self.__maxprice=90

    def sell(self):
        print("Selling Price:",self.__maxprice)
    
    def setmaxprice(self,price):
        self.__maxprice=price


c=Computer()
c.sell

c.__maxprice=1234
c.sell()

c.setmaxprice(10000)
c.sell()