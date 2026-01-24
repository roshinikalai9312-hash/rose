# class bio_data:
#     name = "roshini"
#     age = 23
#     phone = 7339077214

#     def education(self):
#         poy = input("enter the education")
#         print(poy)
#         print("education")
#     def domain(self):
#         domain = input("enter the domain")
#         print(domain)

# obj1 = bio_data()  
# print(obj1.name)
# print(obj1.age)
# print(obj1.phone)
# obj1.education()   
# obj1.domain()  

#constructor___
# class bio_data:
#     def __init__(self,name,age,phone):
#         self.name = name
#         self.age = age
#         self.phone = phone
#     def edu(self,d):
#         print("domain data:",d,self.name) 
#     def __str__(self):
#         return self.name  

# obj1= bio_data("seetharaman",45,8508550849)
# print(obj1.name)
# print(obj1.age)
# obj2= bio_data("kaliselvi",38,7339077214)
# print(obj2.name)
# obj1.edu('data analytics')
# print(obj1)

#encapsulation
# obj1.name ="vaishnavi"
# print(obj1.name)

# class train:                                              ##task
#     def __init__(self,name,gender,age,address,phone_no):
#         self.name = name
#         self.gender = gender
#         self.age = age
#         self.address = address
#         self.phone_no = phone_no
#     def starting_point(self,place):
#         print("starting point of the train:",place)
#     def ending_point(self,place):
#         print("ending point of the train:",place)
#     def __str__(self):
#         return self.name 
# obj1 = train("roshini","female",23,"d.no 1182 kumbakonam salai,keezhakollai,cuddalore",7339077241)
# print(obj1.name)
# print(obj1.gender)
# print(obj1.age)
# print(obj1.address)
# obj1.starting_point("neyveli")
# print(obj1)
# obj1.ending_point("chennai")
# print(obj1)

#encapsulation
# class bank:
#     def __init__(self,name,acc_id,balance):
#         self.name = name
#         self.acc_id = acc_id
#         self.balance = balance
#     def pb(self,loc):
#         print("name:",self.name,", user location:",loc)
#     def getter(self):
#         return self.__balance
#     def setter(self,balance):
#         self.__balance = balance
    
# obj1 =bank("roshini",1209,50000)
# print(obj1.name)
# print(obj1.balance)
# obj1.pb("marungur")
# obj1.balance=100000
# print(obj1.balance)
# print(obj1.getter())
# print(obj1.setter(15000))
# print(obj1.setter())

#abstraction
# from abc import ABC,abstractmethod  #python nu cls1 la pota cls2 la python erukanum elana error 
# class da(ABC):
#     @abstractmethod
#     def python(self):
#         print("if,loop,oop,etc..")
#     def db(self):
#         print("sql,mysqpl,plsql")
#     def dv(self):
#         print("seaborn,matplotlib")
#     @abstractmethod
#     def excel(self):
#         print("ms,360")

# class kkn(da):
#     def r(self):
#         pass
#     def python(self):
#         pass
#     def excel(self):
#         pass
# obj1 = kkn()
# print(obj1.dv())

# class car:
#     def __init__(self,brand_name,color):
#         self.brand_name = brand_name
#         self.color = color
#     def drive_speed(self,velocity):
#         print("car name:",self.brand_name,"velocity of the car:",velocity)
#     def getter(self):
#         return self.brand_name
#     def setter(self,color):
#          self.__color = color

# r1 = car("tesla","yellow")
# print(r1.brand_name)
# print(r1.color)
# r1.drive_speed("70km/h")
# r1.color="blue"
# print(r1.getter())
# r1.setter("Blue")
# print(r1.setter("blue"))
# print(r1.setter())

# abstraction
# from abc import ABC,abstractmethod  
# class fruits(ABC):
#     @abstractmethod
#     def apple (self):
#         print("i like apple")
#     def mango(self):
#        pass
#     @abstractmethod
#     def banana(self):
#         print("i hate banana")


# class fav_fruits(fruits):
#     def pine_apple(self):
#         pass
#     def apple(self):
#         print("apple is in red color")
#     def banana(self):
#         print("banana is in yellow color")
  
# obj1 = fav_fruits()
# print(obj1.apple())
# print(obj1.banana())


