class customer():
    def __init__(self,custId,fname,lname,age,prof):
        self.custId=custId
        self.fname=fname
        self.lname=lname
        self.age=age
        self.prof=prof

    def display_custinfo(self):
        print("Customer Id:",self.custId)
        print("FristName:",self.fname)
        print("LastName:",self.lname)
        print("Age:",self.age)
        print("Profession:",self.prof)


    #staticmethod
    def about_customer():
        print("its about the customer")

c1=customer(101,"Bhuvana","S",27,"Analyst")
c2=customer(102,"Vidya","Sri",20,"pilot")
c1.display_custinfo()
print("-------------------------")
c2.display_custinfo()
customer.about_customer()


