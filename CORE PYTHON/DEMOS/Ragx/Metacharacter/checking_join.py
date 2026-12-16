import re
text = "aaa bbccaaa ddd aaa aa a"
print(re.findall("a{\3}",text))