student = {
    "name":"yash",
    "age":20,
    "cgpa":9.0
}
print(student["name"])

print(student)

student["age"]=21
print(student["ram"]) 
print(student.get("ram")) #koi error nahi dega None ayega

student.update({
    "b":"kumar",
    "age":40
})
print(student)

del student["b"]

print(student)