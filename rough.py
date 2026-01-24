#list []  --ordered and changeable.duplicates ok
# fruits =["apple","banana","orange","mango"]
# print(fruits)
# print(fruits[2])
# print(dir(fruits))  #show what are the things can done by using list like append,sort,clear
# print(fruits.index("orange")) #index used to show the position
# print(fruits.pop(2)) #remove and return the element from the data
# print(help(fruits)) #it explain every things about append clear etc
# print(len(fruits))
# print("apple" in fruits)
# print("pineapple" in fruits)
# fruits.append("pineapple")
# fruits.remove("orange")
# fruits.insert(0,"pineapple")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits.index("mango"))
# print(fruits)

#set{}        --unorder and mutuable,addd/remove but no duplicate
# fruits ={"apple","banana","orange","mango"}
# fruits.add("jackfruit")
# fruits.remove("orange")
# print(fruits.pop())
# fruits.clear()
# print(help(fruits))
# print(fruits)

#tuples()  --ordered and unchangeable.allow duplicate
# fruits =("apple","banana","orange","mango","banana")
# fruits.index(("apple"))
# print(fruits.count("banana"))
# print(fruits)

# dictionaries ----> collection of key values pair each key is unique and it is used to access value

#function --->block of reusable code it help to avoid over writing the code again and again
#reusable for many time
#syntax: def functioname (parameter)

# def hello(name):
#     print("hiiiii",name)
# hello("roshini")
# def add(a, b):
#     return a + b
# print(add(4,8))

for i in range(1,6):
    for j in range(1,i+1):
        print("*",end ="")
    print()

    