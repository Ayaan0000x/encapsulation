class fruitprice:
    __price=25

    def __init__(self,name,priced):

        self.name=name
        self.priced=priced

    def display(self):
        print(f"the nameof the fruit is{self.name} and it is priced at{self.priced}")

        fruitprice.__privatemethod(100)

        print(fruitprice.__price)


              

    def __privatemethod(a):
        print("i am inside a priv method")
        print(f"a={a}")

        



object1=fruitprice("mango",25)

object1.display()

