s = {10,20,30}
print(s)

s= {1,2,3,4,4,4,4,5,6,6,6,6}
print(s)
s.add(7)
print(s)

#there is no indexing

s={} #ye empty dictionary hai

#union

A= {1,2,3}
B ={3,4,5}
A.union(B) # ya A|B bhi kar skte thee

print(A.union(B))
print(A|B)

#intersection

print(A.intersection(B))
print(A&B) # same wahi inter section
