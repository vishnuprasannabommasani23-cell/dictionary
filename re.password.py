import re
password = input("enter password")
pattern =r'^[A-Za-z0-9?._]{8,}$'
if re.match(pattern,password):
    print("vailde pattern")
else:
    print("invalid pattern")
    
