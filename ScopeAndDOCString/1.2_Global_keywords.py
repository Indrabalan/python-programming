def sum(a,b):
    print("Summing")

    c = a + b
    global z
    z = 2
    return c



z = 10

print(sum(4,5))

print(z)