my_list = ["apple","cherry","banana","avacado","kiwi"]
print(my_list)
print(type(my_list))

print(my_list)
print(f"\n{my_list[2]}")
print(f"\n{my_list[2:5]}")


my_list = ["Aman","Yash","Yogesh","Utkarsh","Alok","Ayush Laurya"]

print(my_list)

print(f"Initial location >> {id(my_list)}")

my_list[0] = "Kishan"

print(my_list)

print(f"AfterWards location >> {id(my_list)}")

my_list.append("Aman")
my_list.insert(2,"HoneySingh")
my_list.insert(2,123)

print(my_list)


my_lst = ["Aman","Yash","Yogesh","Utkarsh","Alok","Ayush Laurya","Yash"]

Alok_friends = ["Degi","xyz","1234"]

var1 = "Vikash"

my_lst.extend(var1)
my_lst.extend(Alok_friends)

print(my_lst.pop()) #it also returns the item
print(my_lst)

copy_lst = my_lst.copy() #deep copy
copy2 = my_lst #shallow copy hai  reference hua hai yaha

copy_lst.pop()
copy2.pop()

print(my_lst , id(my_lst))
print(copy_lst, id(copy_lst))
print(copy2,id(copy2))


my_lst.pop(3)
my_lst.remove("Aman")
print(my_lst)



#### index and count

print(f"Yash is index -> {my_lst.index("Yash")}")


num_lst = [4,2,3,4,1,2,10,24,25]


print(num_lst)
num_lst.sort()
num_lst.reverse()
print(num_lst)
