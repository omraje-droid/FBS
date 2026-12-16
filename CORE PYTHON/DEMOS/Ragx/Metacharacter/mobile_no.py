import re

no=input("Enter mobile number:")

if re.match(r"[789]\d{9}$",no):
    print("valid")
else:
    print("Invalid")