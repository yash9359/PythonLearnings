
tup1 = ()
print(tup1)

t = (10,20,30)
print(t)


t= (1,2,3)

print(t[0])

# t[0]=100 #type error

t = (10,10,20)

print(t)

t = (10,"yash",True,3.14)
print(t)

t = 1,2,3

print(type(t))

t = (5) # this is int not tuple

print(type(t))

#List ko tuple bana sakte ho.
l =[1,2,3]
t= tuple(l)
print(t)

# t = tuple("abc")

# print(t);



# for x in t:
#     print(x)

# for i in range(len(t)):
#     print(t[i])

#membership

# print(20 in t)

# a,b,c = t
# print(a)
# print(b)
# print(c)

t = (1,2,3,4,5,6)

a,*b = t

print(a)
print(b) #list return karta hai

# a= (1,2)
# b = (3,4)
# print(a+b)

# print((1,2)*3)


t = (1,2,3,4,5,6,2,3)
print(t.count(2))
print(min(t))
print(max(t))
print(sum(t))
print(sorted(t)) # list