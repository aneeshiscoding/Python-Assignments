class Student():
    def s_details(self,n,a,d):
        self.name=n
        self.age=a
        self.department=d
        print("name = " ,self.name)
        print("age = " ,a)
        print("department = " ,d)

#in order to print a data from a function, you must call the function. 
s1 = Student()
s2 = Student()
s3 = Student()

s1.s_details("anjali", 24, "CSE")
s2.s_details("gokul", 22, "CSE")
s3.s_details("asif", 24, "EEE")