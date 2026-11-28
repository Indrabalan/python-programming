
str1 = "Hello"
str2 = "World"

print(str1+" "+str2)
print(str1,str2)


text1 = "Python Programming"
print(text1[0:6])

print(text1[-6:])

print(text1[::2])

#Reverse

print(text1[::-1])

#String Methods and functions 

text2 = " i love python programming123"
print(text2.strip())
print(text2.title())
print(text2.count("o"))

print(text2.isalpha())
print(text2.isalnum())

name = "madam"

if(name==name[::-1]):
    print("The String is palindrome")
else:
    print("Then String is not a palindrome")    