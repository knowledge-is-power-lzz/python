import re

text = "订单 A123 于 2024-12-04 下单，金额 99.5 元，用户 Tom。"

# 提取数字
print(re.findall(r'-?\d+(?:\.\d+)?', text))   # ['123', '2024', '-12', '-04', '99.5']

# 提取英文单词
print(re.findall(r'[A-Za-z]+', text))         # ['A', 'Tom']

# 提取日期
print(re.findall(r'\d{4}-\d{1,2}-\d{1,2}', text))  # ['2024-12-04']