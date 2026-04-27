class mother:
    def parent(self):
        print("thismis mother class")
class father:
    def parent(self):
        print("this is father class")
class child(mother,father):
    def child(self):
        print("this is from mother & father")
obj=child()
obj.child()
 
