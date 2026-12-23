def factorial(n):
    if n==() or n==1:
        return 1
    else:
        return n*factorial(n-1)
while true:
    print("enter\n1,Fact\n2, NCR\n3,sum of L\n4,SQ of L\n5,Exit")
    ch=int("input("enter a number:"))
n=int(input("enter a value of n:"))
t=int(input("enter a value of r:"))
nCr=factorial(n)/(factorial(r)*factorial(n-r))
print("nCr value = ",nCr)


    
    
