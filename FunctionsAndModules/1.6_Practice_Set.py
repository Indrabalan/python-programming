#1.Define Function

def greet():
    print("Hello, Python Learner..")
greet()



def square(x):
    return x * x


print(square(2))
print(square(5))
print(square(7))


#2.Function Argumants and Return Values


def full_name(first,last):
    print(f"{first}{last}")

full_name("Indrabalan"," Ramadoss")    


def calculate_area(length,width=10):
    print(length*width)


calculate_area(12,18)
calculate_area(12)



#3 Lambda Functions


add = lambda a , b : a + b

print(add(12,5))


square = lambda x : x * x 
numList = [1,2,3,4,5]

print(list(map(square,numList)))

result = []
for num in numList:
    result.append(square(num))


print(result)




#4 Recursion

def factorial(n):

    if n == 0 or n == 1:
        return 1
    return factorial(n-1) * n

print(factorial(4))



#5 Modules and pip 

import math

a = math.sqrt(144)
b = math.sin( math.radians(90) )
print(a)
print(b)


import requests

r = requests.get("https://api.github.com/")

print(r.json())


# 6 . varaible scope and DocString


def increment():
    counter  = 0
    counter +=1

    print(counter)

increment()







