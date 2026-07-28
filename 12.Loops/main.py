# l = [1,2,4]

# for i in l:
#     print(i)

# s = "YASH"

# for ch in s:
#     print(ch)

# st = {
#     "name": "Yash",
#     "age":20
# }
# for key in st:
#     print(key)
# for value in st.values():
#     print(value)
# for key in st.keys():
#         print(key)
# for key,value in st.items():
#      print(key,value)

for i in range(2,10,2):
    print(i)

for  i in range(10,3,-1):
    print(i)

fruites = ["Apple","Banana","Mango"]

for it,val in enumerate(fruites):
    print(it,val)

names =["Yash","GupTa","Om"]
roll = [1,2,3]
for i in range(len(names)):
        print(names[i],roll[i])

#zip

for n,r in zip(names,roll):
     print(n,r)