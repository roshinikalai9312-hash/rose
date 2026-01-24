a=int(input("enter a number"))
num=a
sum=0
temp=0

while num>0:
    temp=num%10
    sum+=temp
    num=num//10

if a%sum==0:
    print("it is a harshad number")
else:
    print("it is not a harshad number")
