# Q1. Difference between Method Overriding and Method Overloading
#Method Overriding is between the parent and the child class.
#In this the child class redefines the method of parent class but the method and the parameter 
#names are same where as in Method Overloading python doesn't support it like jawa and c++ does but
#similar activites can be performed using the default parameters or arguments and also in this the method 
#names are same but there are different no. of parameters

# method overriding
class flower: 
    def fragrance(self):
        return "flowers are pretty"
     
class tulip(flower):
    def fragrance(self):
        return "tulip fragrance: soft and sweet"
       
class sunflower(flower):      
    def fragrance(self):
        return "sunflower fragrance: very less or no fragrance"
    
class lotus(flower):
     def fragrance(self):
         return "lotus: ppeaceful and fresh"
     
#creating obj
obj1=flower()
obj2=tulip()
obj3=sunflower()
obj4=lotus()
  
print(obj1.fragrance())
print(obj2.fragrance())
print(obj3.fragrance())
print(obj4.fragrance())

#method overloading
class Multiply:
    def product(self, *nums):
        result = 1
        for n in nums:
            result *= n
        return result

obj = Multiply()

print(obj.product(5))          
print(obj.product(5, 2))       
print(obj.product(5, 2, 3))    



# Q2. Describe the role and types of constructors in Python with a suitable example.


# Ans:- Constructors are special methods which is used for initializing the object when we create it. The most commonly used constructor is __init__ , it sets up initial values for the variable. It helps in  in defining how objects start. It also improvesreliability and clarity.

# There are two types of constructors default and Parameterixed

class Person:
    def __init__(self):
        self.name = "sneha"
        self.age = "18"
    
    def show(self):
        print(f"Name:- {self.name}")
        print(f"Age:- {self.age}")

student= Person()
student.show()


class Person2:
    def __init__(self,name,age):
        self.n = name
        self.a = age
    
    def show(self):
        print(f"Name:- {self.n}")
        print(f"Age:- {self.a}")

student= Person2("ruchi",19)
student.show()