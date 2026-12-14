l = [5,10,15,20]

# index = 0
# for item in l:
#     print(f"The item number is {index} is {item}")
#     index += 1 

#This can be simplified using numbers enumerate function

for index, item in enumerate(l):
    print(f"The item number at index {index} is {item}")