import re

text = "abc dog cat mat boy help happy"

print(re.findall(r"dog|cat",text))