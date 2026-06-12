class Father:
    def property(self):
        pass

    def business(self):
        pass

class Son(Father):
    def study(self):
        print("son study")
    
class Daughter(Father):
    def dance(self):
        print("dau dance")

class GrandChild(Son,Daughter):
    def gaming(self):
        print("game")
c=GrandChild()
c.gaming()
c.dance()
c.study()


