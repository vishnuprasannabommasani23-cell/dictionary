import re
text = "This is  is a simple simple of of regex"
pattern = r"\b(\w+)\s+\1\b"
repeats =re.findall(pattern,text,flags=re.IGNORECASE)
print("Repeated words found:", repeats)

