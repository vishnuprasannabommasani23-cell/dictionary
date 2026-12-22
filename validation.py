roll_no ="MCA101"
print(roll_no.isalnum())
print(roll_no.isdigit())
text = input("Enter age:")
if text.isdigit():
    age = int(text)
    print("valid number:",age)
else:
    print("digits only,please")



print("programme:",roll_no[:3])
print("roll _number:",roll_no[3:])

    
