def factorial(n):
    if n==() or n==1:
        return 1
    else:
        return n*factorial(n-1)
n=int(input("enter a value of n:"))
t=int(input("enter a value of r:"))
nCr=factorial(n)/(factorial(r)*factorial(n-r))
print("nCr value = ",nCr)


    
    
