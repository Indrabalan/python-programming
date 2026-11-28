#Recursion python

#function calling itself to solve a problem

def sum_to(n):
    if n==0 or n==1  :
        return 0
    print(n)
    return n+sum_to(n-1)

print(sum_to(5))

