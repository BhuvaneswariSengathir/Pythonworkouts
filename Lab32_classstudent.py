


class Student():
    def __init__(self,sid ,sname ,mark1 ,mark2 ,mark3):
        self.studid=sid
        self.studname=sname
        self.m1=mark1
        self.m2=mark2
        self.m3=mark3

    def displaystudtentinfo(self):
        print("**********Student Info**********")
        print("Student Id:" ,self.studid)
        print("Student Name:", self.studname)
        print("Student mark1:",self. m1)
        print("Student mark2:",self. m2)
        print("Student mark3:",self. m3)

    def calculatemarks(self):
        totalmarks = self.m1 +self.m2 +self.m3
        print("+++++++++")
        print("Total Marks:" ,totalmarks)

s1 =Student(101 ,"Bhuvana" ,56 ,67 ,78)
s1.displaystudtentinfo()
s1.calculatemarks()

s2 =Student(101 ,"Keerthi" ,66 ,77 ,88)
s2.displaystudtentinfo()
s2.calculatemarks()