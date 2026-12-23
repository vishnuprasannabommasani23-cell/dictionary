def sumSquares(numbers):
    total=0
    for num in numbers:
        total=total+(num*num)
    return total
list1=[3,4,6,7]
print("sum of Squares =",sumSquares(list1))
