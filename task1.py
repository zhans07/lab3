class aaa:
    def __init__(self):
        self.text = ""
    def getstring(self):
        self.text = input("input string: ")
    def printstring(self):
        print(self.text.upper())
a = aaa()
a.getstring()
a.printstring()
