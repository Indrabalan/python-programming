
def add(a,b):
    return a+b

c = add(10,20)

print(c)

#default arguments

def add(a,b,plus=20):
    return a+b+plus

c = add(20,20,40)
print(c)


#keywords arguments

def add(a,b):
    return a+b

c = add(b=45,a=55)
print(c)