class point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(self.x ," ," ,self.y)

    def move(self, a, b):
        self.x = a
        self.y = b

    def dist(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        distance = (dx**2 + dy**2) ** 0.5
        return distance 
    
p1 = point(1, 2)
p2 = point(4, 6)

p1.show()
p2.show()

print("Distance:", p1.dist(p2))
