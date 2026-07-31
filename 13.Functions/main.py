def fn():
    print("Hello this is yash")
fn()

def my_fn(a=10,b=20):

    '''sum of two no'''

    if(type(a)==int and type(b)==int):
        result = a+b
        print(result)
    else:
        print("Invalid input,please enter 2 Valid Numbers.")
    
my_fn(2,3)

my_fn(5,"yash")
my_fn()

def addition(*num):
    res = sum(num)
    print(res)
addition(2,3,4,5,6)

def unknown1(**val):
    for k,v in val.items():
        print(k,v)
unknown1(name="yash",age=10)