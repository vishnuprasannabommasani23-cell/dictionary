class student:
    def __init__(self,name,rno,prgm,course):
        self.name = name
        self.course = course
        self.prgm = prgm
        self.rno = rno
    def display(self):
        print(self.name,self.rno,self.course,self.prgm)
s1 = student("ram",134,"python","mca")
s1.display()

            
