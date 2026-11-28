class point():

    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __str__(self):
        return f"({self.x},{self.y})"

object=point(20,45)
print(object)
    