class shape:
    def area(self):
        print(0)

class rectangle(shape):
    def __init__(self, length, width):
        self.len = length
        self.wid = width

    def area(self):
        print(self.len*self.wid)

a = shape()
a.area()

b = rectangle(7, 8)
b.area()