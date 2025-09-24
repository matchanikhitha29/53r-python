# multilevel inheritancee
class parentActor:
    def __init__(self,name,pworth):
        self.pname=name
        self.pworth=pworth
        print(f"{self.pname} is a parent")
    def passests(self):
        print(f"{self.pname} assests are {self.pworth} cr ")
class childActor(parentActor):
    def __init__(self,pname,cname,pworth):
        super().__init__(pname,pworth)
        self.cname=cname
        print(f"{self.cname} is came by the reference of {self.pname}")
    def cassests(self,worth):
        self.cworth=worth
        print(f"{self.cname} is having worth of {self.cworth} cr")
    def Totalassests(self):
        print(f"totalassests of {self.cname} is {self.pworth+self.cworth}")

ramcharan=childActor("chiranjeevi","ramcharan",100)
ramcharan.cassests(75)
ramcharan.Totalassests()
ramcharan.passests()                                                                                                             
