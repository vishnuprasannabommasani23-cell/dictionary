def sum_of_digits(n):
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit
        return total
num= int (input("Enter a number:"))
result = sum of digits(num)
print("sum of digits:",result)


  
