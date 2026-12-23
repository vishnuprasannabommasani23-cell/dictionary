fruits=["apple","pineapple"]
it=iter(fruits)
while True :
    try:
        item =next(it)
        print(item)
    except StopIteration :
        break
