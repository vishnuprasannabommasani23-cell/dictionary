class student:
    def read(self):
        self.roll_no = int(input("enter roll number"))
        self.name = input("enter name")
        self.course = input("enter coursename")
        self.program = input("enter program name")
    def show(self):
        print(f"Name",{self.name})
s1 = student()
s1.read()
s1.show()
            
