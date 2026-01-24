# class laptop:
#     price =0
#     processor =" " 
#     ram = " "

# hp=laptop()
# lenova=laptop()
# dell=laptop()

# hp.price=500000
# hp.processor="13"
# hp.ram="6gb"
    
# dell.price=600000
# dell.processor="18"
# dell.ram="4gb" 

# print(hp.processor)


# class kodaikanal:
#     name =""
#     age =""
#     def mountain(self,name):
#         print("i love to watch mountains",name)
#     def chocolate(self,name):
#         print("dark and white chocolate are very famous here",name)

# r1=kodaikanal()
# r1.name="roshini"
# r1.age= "23"
# print(r1.name)
# print(r1.age)
# print(r1.mountain(r1.name))
# print(r1.chocolate(r1.name))


class school:
    def __init__(self):
        self.name =""
    def present(self):
        print(self.name,"is present")
    def absent(self):
        print(self.name," is absent")
v1=school()
v1.name="vasanth"
print(v1.present())
print(v1.absent())