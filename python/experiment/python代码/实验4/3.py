s = input("请输入字符串: ")
sub = input("请输入要查找/替换的子串: ")
new = input("请输入替换成的子串: ")
sep = input("请输入分割/连接用的分隔符: ")

# 1. 查找
pos=-1
pos = s.find(sub)
if pos != -1:
    print(f"子串 '{sub}' 第一次出现在索引 {pos}")
else:
    print(f"未找到子串 '{sub}'")

# 2. 替换
replaced = s.replace(sub, new)
print(f"替换后: {replaced}")

# 3. 分割
parts = s.split(sep)
print(f"按 '{sep}' 分割: {parts}")

# 4. 连接
joined = sep.join(parts)
print(f"用 '{sep}' 连接: {joined}")