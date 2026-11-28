 
name = "Hello world"

print(name)

print(len(name))

print(name.upper(),name)

print(name.lower())

print(name.capitalize())

print(name.title())

text = " python java spring boot "

print(text.strip())
print(text.lstrip())
print(text.rstrip())


text = " Python is fun and fun and fun"

print(text.find("is"))
print(text.replace("fun","awesome"))

fruits = "Apples,Bananas,Pineappls"
print(fruits.split(","))

print(",".join(['Apples', 'Bananas', 'Pineappls']))


text = "Python123"

print(text.isalnum())
print(text.isdigit())
print(text.isalpha())
print(text.isspace())
