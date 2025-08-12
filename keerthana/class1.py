class A:
    def init_(self):
        self.name= 'Richard'
        self.age=23
    def getname (self):
        return self.name
class B:
    def init_(self):
        self.name='Richard'
        self.id='32'
    def getname(self):
        return self.name
class C(A,B):
    def init_(self):
        A_init_(self)
        B_init_(self)
    def getname(self):
        return self.name
    def getage (self):
        return self.age
    def getid(self):
        return self.id
C1=C()
print(C1.getname())
print(C1.getage())
print(C1.getid())

    
