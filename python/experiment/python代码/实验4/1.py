s = input("请输入字符串: ")

letters = sum(c.isalpha() for c in s)
digits  = sum(c.isdigit() for c in s)
spaces  = s.count(' ')
others  = len(s) - letters - digits - spaces

print(f"字符串长度: {len(s)}")
print(f"字母数    : {letters}")
print(f"数字数    : {digits}")
print(f"空格数    : {spaces}")
print(f"其他字符数: {others}")