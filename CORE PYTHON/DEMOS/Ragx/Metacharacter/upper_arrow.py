#2. ^  This is used for check first vaule only.
import re

text = "Hi am om"

# if re.search ("^Hi",text):
#    print("found")
# else:
#     print("not found")

print(re.findall("^Hi",text))