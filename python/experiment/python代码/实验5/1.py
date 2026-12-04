import re

def is_phone(s):
    return bool(re.fullmatch(r'1[3-9]\d{9}', s))

def is_email(s):
    return bool(re.fullmatch(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', s))

def is_idcard(s):
    return bool(re.fullmatch(r'[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]', s))

print(is_phone('13812345678'))          # True
print(is_email('test@example.com'))     # True
print(is_idcard('11010519491231002X'))  # True