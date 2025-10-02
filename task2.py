class shape:
    def area(self):
        print(0)

class square(shape):
    def __init__(self, length):
        self.len = length

    def area(self):
        print(self.len**2)

a = shape()
a.area()

b = square(7)
b.area()
