#private method accesing using public method
class Student:
    def __init__(self,name,rollno,age):
        self.name=name
        self._rollno=rollno #protected instance variable
        self.__age=age      #private instance variable
    def __display(self): #privatemethod 
        print(f"Hi my name is {self.name} my age is {self.__age} and my rollno is {self._rollno}")
    def displayPrivateData(self):
        self.__display()
s1=Student("likhitha",23,20)
s1.displayPrivateData()   


#name mangling
class Student:
    def __init__(self,name,rollno,age):
        self.name=name
        self._rollno=rollno #protected instance variable
        self.__age=age      #private instance variable
    def __display(self): #privatemethod 
        print(f"Hi my name is {self.name} my age is {self.__age} and my rollno is {self._rollno}")
    def displayPrivateData(self):
        self.__display()
s1=Student("likhitha",23,20)
print(dir(s1))
print(s1._Student__age)
s1._Student__display()


#Getter and Setter methods
class Student:
    def __init__(self,name,rollno,age):
        self.name=name
        self._rollno=rollno #protected instance variable
        self.__age=age      #private instance variable
    def get_age(self):
        return self.__age
    def set_age(self,age):
        if age>35:
            print("Invalid age: age should be less than 35")
        else:
            self.__age=age
s1=Student("Rahul",23,20)
print(f"Before setting the age is:{s1.get_age()}")
s1.set_age(18)
print(f"After setting the age is:{s1.get_age()}")
