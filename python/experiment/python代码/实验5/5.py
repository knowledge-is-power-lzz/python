import re

text = "2024-12-04 下单,2024-12-05 发货,2023-1-5 备注"
pattern = r'\d{4}-\d{1,2}-\d{1,2}'

count = len(re.findall(pattern, text))
print(count)   # 3