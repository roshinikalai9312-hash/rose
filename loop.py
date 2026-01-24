#for loop example

# fruits=["mango","pineapple","fig"]
# for i in fruits: 
#     print(f"i like {i}")

#while loop

# i=input("name:")
# while i == "roshini":
#     print(i)
# else:
#     print("roshini seetharaman")

# nested loop
# for i in range(2, 3):             # Outer loop → table number (2)
#   for j in range(1, 11):        # Inner loop → multiplier (1 to 10)
#        print(f"{i} x {j} = {i * j}")

#break 
#for i in range(1, 10):
#    if i == 6:
#        break     # stop the loop when i becomes 6
#    print(i)

#continue
# for i in range(1, 7):
#     if i == 3:
#         continue   # skip the rest of the code when i is 3
#     print(i)

#pass
# for i in range(1, 6):
#     if i == 3:
#         pass      # does nothing — just a placeholder
#     print(i)



for i in range(1, 5):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()