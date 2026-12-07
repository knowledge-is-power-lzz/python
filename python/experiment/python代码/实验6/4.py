from functools import reduce
nums = [1, 2, 3, 4, 5]

# 每个元素平方
print(list(map(lambda x: x ** 2, nums)))      # [1, 4, 9, 16, 25]

# 每个元素加 10
print(list(map(lambda x: x + 10, nums)))      # [11, 12, 13, 14, 15]

# 多个列表同时映射（元素个数取最短）
a = [1, 2, 3]
b = [10, 20, 30]
print(list(map(lambda x, y: x + y, a, b)))    # [11, 22, 33]

nums = [1, 2, 3, 4, 5, 6, 7, 8]

# 保留偶数
print(list(filter(lambda x: x % 2 == 0, nums)))   # [2, 4, 6, 8]

# 保留大于 5 的
print(list(filter(lambda x: x > 5, nums)))         # [6, 7, 8]

# 保留非空字符串
words = ["apple", "", "banana", "", "cherry"]
print(list(filter(lambda s: s != "", words)))      # ['apple', 'banana', 'cherry']

nums = [1, 2, 3, 4, 5]

# 求和
print(reduce(lambda x, y: x + y, nums))        # 15
# 过程：((((1+2)+3)+4)+5)

# 求积
print(reduce(lambda x, y: x * y, nums))        # 120

# 求最大值
print(reduce(lambda x, y: x if x > y else y, nums))   # 5

# 带初始值（第三个参数）
print(reduce(lambda x, y: x + y, nums, 100))   # 115