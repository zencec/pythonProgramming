class rectangle():
    def __init__(self,l,b):
        self.__length = l
        self.__breadth = b
    def area(self):
        return self.__length * self.__breadth
    def perimeter(self):
        return 2*(self.__length + self.__breadth)
    def __eq__(self, other):
        return self.area() == other.area()
    
    def __lt__(self, other):
        return self.area() < other.area()

    def __gt__(self, other):
        return self.area() > other.area()

r1 = rectangle(10,20)
r2 = rectangle(5,10)
if r1 > r2:
    print("Rectangle 1 is larger than Rectangle 2")
elif r1 < r2:
    print("Rectangle 1 is smaller than Rectangle 2")
else:
    print("Rectangle 1 is equal to Rectangle 2")
   


        