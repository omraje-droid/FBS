import re
text = "123 abcd 786 ahkd3"
var = re.findall("[0-9]",text)
print(var)