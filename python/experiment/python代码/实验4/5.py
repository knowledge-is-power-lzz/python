text = input("请输入文本: ")

# ===== 1. 单词统计 =====
words = text.split()
print(f"\n单词数: {len(words)}")
print(f"字符数: {len(text)}")

# ===== 2. 加密（每个字母后移 3 位）=====
enc = ""
for ch in text:
    if ch.isalpha():
        base = ord('a') if ch.islower() else ord('A')
        enc += chr((ord(ch) - base + 3) % 26 + base)
    else:
        enc += ch
print(f"加密: {enc}")

# ===== 3. 解密（反向移 3 位）=====
dec = ""
for ch in enc:
    if ch.isalpha():
        base = ord('a') if ch.islower() else ord('A')
        dec += chr((ord(ch) - base - 3) % 26 + base)
    else:
        dec += ch
print(f"解密: {dec}")