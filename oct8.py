# def sum1(a,b): 
#  print(a+b)
# def sum1(a,b):
#     return a+b
# print(sum1(4,8))    

# def m(a,b):                   ----> inbuilt funct(max,min,count)
#     if a>=b:
#         return a
#     else:
#         return b
    
# print(m(88,2)

# import math as m
# print(m.pow(2,3))
# print(m.cbrt(45))
# print(round(8.5))
# print(m.ceil(8.15))  # ----> max
# print(m.floor(8.25))  # ---->min

# print(m.copysign(20,-10))
# print(m.factorial(6))

# l1=[2,20,3,5,7]
# print(m.fsum(l1))
# print(m.prod(l1))

# print(m.isclose(1.1,1.9,abs_tol=0.7))

#recursive function

# def a1(n):
#     if n == 1:
#         return 1
#     else:
#         return n + a1(n - 1)   # 6+a1(6-1)=5+a1(5-1)=4+a1(4-1)=3+a1(3-1)=2+a1(2-1)=1
# print(a1(6))


# def a1(n):
#     if n == 1:
#         return 1
#     else:
#         return n * a1(n - 1)
# print(a1(4))

#a=int(input("enter a number:"))

# def a1(a):
#     if a == 0:
#         return 0
#     else :
#         return (a % 10) + a1(a //10)
# print(a1(2428))

# try:
#    a = int(input("enter number:"))
#    b = int(input("enter another number:"))
#    c = a /b 
#    print(c)
# except ZeroDivisionError:
#    print("b cannot be zero")
# except ValueError:
#    print("enter the integer value")
# except:
#    print("error")
# finally:
#    print("end")

# try:
#    a = int(input("enter value1:"))
#    b = int(input("enter value 2:"))
#    c = a* b
#    print(c)
# except ValueError:
#    print("enter integer value")
# finally:
#    print("end")

# lambda funct

# def sum1(a,b,c):
#     return a+b+c
# print(sum1(2,3,4))

# r1 = lambda a,b,c : a*b*c
# print(r1(2,4,6))

# a1 = lambda a,b,c : a-b-c
# print(a1(8,4,9))

# s1 = lambda * args :sum(args)    # * user kita erundhu evlo input venumnalum vangikalam
# print(s1(2,4,6,8,10))

# print((lambda a,b : a*4 + b*4)(2,4))

# print((lambda a,b,c: a*2 + b*4 - c*3)(2,4,6))

# print((lambda a,b,c: a*b + b*c - c*a)(2,4,6))

# r1 = [2,4,6,8,10]         # r1 la erukura list value la square agi r2 la list ha kadaikum
# r2=[]                          
# for i in r1:
#     temp = lambda i : i**2
#     r2.append(temp(i))
# print(r2)

# a1 = [1,2,3,4,5,6]
# b1=[]
# for i in a1:
#     temp = lambda i : i +2
#     b1.append(temp(i))
# print(b1)


# import math as m
# l1=[25,36,49,64,81,4,9]
# l2=[]
# for i in l1:
#     x = lambda i : m.sqrt(i)
#     l2.append(x(i))
# print(l2)

# r1=["r","o","s","h","i","n","i"]
# r2=[]
# for i in r1:
#     s = lambda i : i [::-1]    
#     r2.append(s(i))
# print(r2)

# def sum(n):
#     if n==0:
#         return n
#     else:
#         return n+ sum(n-1)

# print("i miss my roshini this much times->",sum(998))
# i=1
# while i>=0:
#     print("i miss my asif ehhh")

# map(def or eqn or lamba , sequence)

# s1=[1,2,3,4,5]
# def a(n):
#     return n*n
# print(map(a,s1))

# s1=[1,2,3,4,5]
# def a(n):
#     return n*n
# print(list(map(a,s1)))

# l1 =[2,4,6,8]
# def r(n):
#     return n**2 + n *2
# print(list(map(r,l1)))

# import math as m
# def r(x):
#     return m.sqrt(x)
# print(list(map(r,l1)))

# a1 = input(" enter some value :").split(',')
# a2 = list (map(int,input("enter the value").split()))
# print(a2)

# b = [2,4,6,8]
# x = list (map(lambda a: a*2),b)
# print(x)

# r1 =[1,2,3,4,5]    doubt
# def s(n,m):
#     return n+m
# print(list(map(s,r1)))

#filter
# f1=[1,2,3,45,6,7,8,2,6,45,7,4]
# def b(n):
#     if n>=5:
#         return True
#     else:
#         return False
# print(list(filter(b,f1)))

# f1=[1,2,3,45,6,7,8,2,6,45,7,4]
# print(list(filter(lambda n : n >= 5 ,f1)))

#reduce function   list kula aggregate funct use pananum

# import functools as f
# v1=list(range(100,150,3))
# def m(a,b):
#     if a>=b:
#         return a
#     else:
#         return b
# print(f.reduce(m,v1))

# print(max(v1))

# v2=[1,33,2,4]

# print(f.reduce(lambda a,b :a if a<=b else b,v2)) #to calc min

# def rose(a,b):
#     return a+b
# print(f.reduce(rose,v1))

# from sympy import symbols ,expand
# x = symbols('x')
# y = symbols('y')
# print(list(map(lambda i: expand((x+y)**i),range(0,5))))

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

