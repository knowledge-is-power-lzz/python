import re

m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', '2024-12-04')
print(m.group(1))  # 2024
print(m.group(2))  # 12
print(m.group(3))  # 04

m = re.fullmatch(r'(https?)://([^/]+)(/.*)?', 'https://www.example.com/path')
print(m.group(1))  # https
print(m.group(2))  # www.example.com
print(m.group(3))  # /path