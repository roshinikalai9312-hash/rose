# l1=[1,2,3,4]
# l2=[2,3,4,5]
# def add(a ,b):
#         return a+b
# print(list(map(add,l1,l2)))

# r1=[2,4,6,8]
# print(list(map(lambda x:x*2,r1)))
# import math
# print(list(map(lambda x:math.sqrt(x),r1)))

# r1=[2,4,6,8]
# print(set(map(lambda x:x*2,r1)))

# r1=[2,4,6,8]
# print(tuple(map(lambda x:x*2,r1)))

# from functools import reduce
# print(reduce(lambda x,y:x+y ,r1))

# #while loop
# a=0
# while a<=5:
#         print("roshini is a beautiful gurllll")
#         a += 1

#for loop
# for i in range(1,11,2):
#     print(i)
# print("happy ending")

# for i in reversed(range(1,11)):
#     print(i)
# print("happy ending")         

# name ="mohammed asif"
# for i in name:
#     if i == "s":
#         continue
#     else:
#         print(i)


# name ="roshini"
# for i in name:
#     if i == "i":
#         break
#     else:
#         print(i)

# import math
# a=[1,2,3,4,5]
# print(list( map(lambda n:n(n + 1)*(n+ 2)*(n + 3) + 1 ,
#           int(math.sqrt(n(n + 1)*(n+ 2)*(n + 3) + 1 )),a)))

# a1 = list(map(int,input(" enter some value :").split( )))
# print(list(filter(lambda n : n < 18 ,a1)))