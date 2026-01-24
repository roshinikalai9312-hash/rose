# inheritance
# single inheritance

# class ds:
#     ml ="reg,,...models"
#     def python (self):
#         print("ds pyhton")
#     def sql(self):
#         print("ds sql")
# class kkn(ds):
#     no_of_student =1000
#     def excel(self):
#         print("excel in kkn")
# class navalur(ds):
#     no_of_student=2000
#     def java(self):
#         print("java in navalur")


# obj1 = ds()
# print(obj1.python())

# r1=kkn()
# print(r1.python())

# r2=navalur()
# print(r2.java())
# print(r2.ml)

#multilevel
# class grand_father:
#     hair_color ="white"
#     def details(self):
#         print("gf details")
# class father(grand_father):
#     weight = 65
#     def father_details(self):
#         print("father details")
# class son(father):
#     def sons_details(self):
#         print("sons details")
# f1=father()
# print(f1.hair_color)

# s1=son()
# print(s1.weight)

 #multiple inherritancae

# class father:
#     age=40
#     def height(self):
#         print("father class detail")

# class mother:
#     weight = 50
#     age =30
#     def weight(self):
#         print("mother class detail")

# class son(father,mother):
#     hair_color ="yellow"
#     def dedtails(self):
#         print("son class details")

# r1 =son()
# print(r1.age)
# print(r1.weight)
# print(r1.height)
# print(son.mro())

#multipath
# class bike:
#     def seat(self):
#         print("bike seat")
#     def cc(self):
#         print("cc of bike")

# class hero(bike):
#     def col(self):
#         print("hero color")

# class honda(bike):
#     def wheels(self):
#         print("honda wheels")

# class hh(hero,honda):
#     def price(self):
#         print("price of bike")

# v1 =hh()
# print(v1.seat())

#polymorphism
#methodoverloads
# class s1:
#     def add(self,a):
#         return a
#     def add(self,a,b):
#         return a+b
#     def add(self,a,b,c):
#         return a+b+c
    
# s=s1()
# print(s.add(1,2,3))
# print(s.add(1,2))

# from multipledispatch import dispatch
# class s1:
#     @dispatch(int)
#     def add(self,a):
#         return a
#     @dispatch(int,int)
#     def add(self,a,b):
#         return a+b
#     @dispatch(int,int,int)
#     def add(self,a,b,c):
#         return a+b+c
# s =s1()
# print(s.add(1,2,3))
# print(s.add(1,2))

#method overriding
# class gf:
#     def age(self):
#         print("gf age")
# class father(gf):
#     def age(self):
#         super().age()
#         print("father age")
# class son(father):
#     def age(self):
#         super().age()
#         print("son age")

# s1=son()
# print(s1.age())

#operator overload ----operator ha customise panurathu
# class vector:
#     def __init__(self,x,y):
#         self.x =x
#         self.y = y
#     def __add__(self,other):
#         return vector(self.x*other.x,self.y+other.y)
#     def __str__(self):
#         return f"vector({self.x},{self.y})"

# v1=vector(10,80)
# v2=vector(100,50)
# v=v1+v2
# print(v)



import numpy as np
# n1 = np.array([1,2,3,4])
# print(n1)
# print(n1.size)
# print(n1.shape)
# print(n1.ndim)
# print(n1.itemsize)
# print(n1.dtype)
# print(n1.nbytes)

# n2 = np.array([[1,2,3],[4,5,6]])
# print(n2)
# print(n2.size)
# print(n2.shape)
# print(n2.ndim)
# print(n2.itemsize)
# print(n2.dtype)
# print(n2.nbytes)

# n3 =np.array([[[1,2,3],[4,5,6],[7,8,9]],[[1,2,3],[4,5,6],[9,8,7]]])
# print(n3)
# print(n3.size)
# print(n3.shape)
# print(n3.ndim)
# print(n3.itemsize)
# print(n3.dtype)
# print(n3.nbytes)

# n4 =np.array([[[1,2,3],[4,5,6],[7,8,9]],[[4,5,6],[9,8,7]]])
# print(n4)

# print(np.arange(50,100,2))
# n1 =np.array([1,2,3,4,5,6,7,8,9,10,11,12])

# n2=n1[np.newaxis,:]
# print(n2)

# n2=n1[:,np.newaxis]
# print(n2)

# print(n1.reshape(3,3))
# print(np.resize(n1,(3,3)))

# print(np.resize(n1,(2,2,3)))
# print(n1[(n1>5)&(n1<11)])
# print(n1.sum())
# print(n1.prod())
# print(n1.mean())

# r1=np.array([[1,3,4],[5,6,7]])
# r2 = np.array([[1,2,3]])
# r3 = np.vstack((r1, r2))
# print(r3)

# r4 = np. array([[1],[2],[3]])
# print(np.hstack((r3, r4)))

# r5=np.array([[1,3,4],[5,6,7],[8,9,0]])
# print(np.vsplit(r5,3))

print(np.random.rand(3,3))
print(np.random.rand(2,3,3))
print(np.random.rand(50))