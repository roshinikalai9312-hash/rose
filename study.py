#1. number is even or odd

# a=int(input("enter a number:"))
# if a % 2 == 0:
#     print("even")
# else:
#     print("odd")

# 2.largest of three number    10,25,18    
# print(max(10,25,18))
# a=10 
# b=25
# c=18
# if a>b and a>c:
#     print(a)
# elif b>a and b>c:
#     print(b)
# else:
#     print(c)

# 3.check number is positive negative or zero
# a=int(input("enter a number:"))
# if a == 0:
#     print("zero")
# elif a>0:
#     print("positive")
# else:
#     print("negative")

# 4.first 10 number of table 5
# for i in range(1,11):
#     print(5*1)

# 5.verse of a string
# a="roshini"
# print(a[::-1])

# 6.palindrome or not
# a=int(input("enter a number:"))
# b=int(str(a)[::-1])
# if a == b:
#     print("palindrome")
# else:
#     print("not palindrome")

# 7.sum of digits
# a = 123
# total = 0

# for digit in str(a):
#     total += int(digit)

# print(total)

# 8.swap a=5 b=10 as a=10 b=5
# a=5
# b=10
# print("a=",b)
# print("b=",a)

# 9.number is prime or not
# n = int(input("Enter a number: "))

# if n < 2:
#     print("Not Prime")
# else:
#     for i in range(2, n):
#         if n % i == 0:
#             print("Not Prime")
#             break
#     else:
#         print("Prime")


import pandas as pd


data = {
    "Name": ["vaishu", "rose", "srini"],
    "Age": [25, 23, 20],
    "City": ["Cuddalore", "neyveli", "panruti"]
}

df = pd.DataFrame(data)

print(df)