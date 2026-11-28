class computer:
    def __init__(self):
        self.__maxprice=900

    def sell(self):
        print(f"selling price is {self.__maxprice}")

    def setmaxprice(self,price):
        self.__maxprice=price

object1=computer()

object1.sell()



object1.__maxprice=1200

object1.sell()

object1.setmaxprice(1400)
object1.sell()
