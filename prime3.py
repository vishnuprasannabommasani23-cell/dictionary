start=int(input("enter a number"))
end=int(input("enter anumber"))
for n in range(start,end +1):
  if n>1:
      for i in range(2,n):
               
   If n % i== 0:
        break
    else:
        print(n)
