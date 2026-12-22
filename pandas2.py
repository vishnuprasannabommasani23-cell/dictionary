import pandas as p
d1 = {
    "rno":[10,20,30,40,50],
    "name":["ravi","vishnu","teja","krishna","ram"],
    "program":[1111,2222,3333,4444,5555]
}
dd=p.DataFrame(d1)
print(dd)






  rno     name  program
0   10     ravi     1111
1   20   vishnu     2222
2   30     teja     3333
3   40  krishna     4444
4   50      ram     5555
