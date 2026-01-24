import pandas as pd
#series --- 1 dimensional single column
# rose = [12,9,200.0,2002]
# series = pd.Series(rose,index=["a","b","c","d"])
# print(series)

# calories = {"day 1":1750,"day 2":2100,"day 3":1700}
# a1 = pd.Series(calories)
# print(a1.loc["day 2"])

# a1.loc["day 3"] += 500    #updating values,loc-used to fix
# print(a1[a1>=2000])        #filter data

#DataFrame--- data structure with rows and column 2 dimn
# data={"name":["rose","yellow","skyblue"],
#       "age":[22,24,26]}
# df=pd.DataFrame(data,index=["1","2","3",])
# print(df)
# print(df.loc["2"])

# to add colm
# df["job"]=["cook","cashier","teacher"]

# add new row
# r1=pd.DataFrame([{"name":"pink","age":28,"job":"driver"},
#                  {"name":"violet","age":30,"job":"lawyer"}]
#                 ,index=["4","5"])
# r2=pd.concat([df,r1])
# print(r2)


# import matplotlib.pyplot as plt
# x = [2023,2024,2025,2026]         #basic plot
# y = [15,25,30,20]
# plt.plot(x,y)
# plt.show()

import matplotlib.pyplot as plt
# x = [2023,2024,2025,2026]          # label
# y = [15,25,30,20]
# plt.plot(x,y, marker =".",
#          markersize=10,
#          markerfacecolor="yellow",
#          markeredgecolor="yellow",
#          linestyle="dotted",
#          linewidth=4)  
# plt.title("class size",fontsize=20,
#           family="Times New Roman",fontweight="bold",
#           color="red"
#           ) 
# plt.xlabel("year",fontsize=20,
#           family="Times New Roman",fontweight="bold",
#           color="red") 
# plt.ylabel("students",fontsize=20,
#           family="Times New Roman",fontweight="bold",
#           color="red") 
# plt.tick_params(axis="both",
#                 colors="orange")
# plt.xticks(x)
# plt.show()                            

x=[1,2,3,4,5]                               # grid func
y=[5,10,15,20,25]
plt.grid(axis="x",linewidth=2,
         color="pink",linestyle="dashed")
plt.plot(x,y)
plt.show()  

categories=["grains","fruit","vegetables","protein","dairy","sweets"]   #  bar chart
values=[4,3,2,5,3,1]  
# plt.bar(categories,values,color="yellow")    #------->verticalbar
# plt.barh(categories,values,color="yellow")   #------->horizontal bar
plt.title("daily consumption")
plt.xlabel("food")
plt.ylabel("quantity")

plt.pie(values,labels=categories,autopct ="%1.1f",explode=[0,0,0,0,0.1,0])                #piechart
      
plt.scatter(categories,values)      #------------>scatter
plt.show() 

