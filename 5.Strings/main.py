# strings in python
# Indexing and slicing

# couple = "Rohan & Sonam"

# print(type(couple))

# print("count of character->",len(couple))

# print(couple[1])
# print(couple[0:5])


# first_char = couple[0]
# print(f"first_char->: {first_char}")


# boy  = couple[0:5]

# girl = couple[8:13]

# print(f"No of Boys: {boy}  , No of Girls: {girl}")

# last_char = couple[-2]

# print(last_char)

# skip_variable = couple[0::2]
# print(skip_variable)

# reverse_string = couple[::-1]
# reverse2_string = couple[::-2]


# print(reverse_string)
# print(reverse2_string)


## String Operations

# a = "Rohan"
# b = "Sonam"
# c = 50

# print(a + b)
# print(a + " & " + b)
# print(a*3)
# print("R" in  a)#Membership
# print(len(a)) #length


## Methods in Strings



# def my_fn():

#     a = 5
#     b = 10

#     result = a * b
#     print(result)
#     result2 = result // 2

#     print(result2)

# my_fn()
# my_fn()




# message = " Learn Python! "

# print(message.lower())
# print(message.strip())
# print(message.replace("Python","Coding").strip())
# print(message.find("P"))
# print(message.count("P"))
# print(message.startswith(" "))


csv_data = "apple,banana,cherry"

result = csv_data.split(",")

print(result)


a = "yash"
print(a)
print("current loaction:",id(a))
a="Gupta"

print(id(a)) 