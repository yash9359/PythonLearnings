## fstring

name = "Yash"
city = "Kanpur"


print(f"Hello everyone,meet {name}. {name} is from {city}. {name} is a professional FullStackAI Engineer")

a = 10
b = 3

print(f"{a} / {b} = {a/b:.2f}")


### docString


def my_fn():

    '''
    This is a fn that returns the half of product
    '''
    
    a= 10
    b=3
    prod = a*b
    result = prod//2

    print(result)

my_fn()

name = "yash"


print(my_fn.__doc__)