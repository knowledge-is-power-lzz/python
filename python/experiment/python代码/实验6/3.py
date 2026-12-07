def factorial(n):
    if n < 0:
        raise ValueError("阶乘不支持负数")
    if n in (0, 1):          # 终止条件
        return 1
    return n * factorial(n - 1)   # 递归关系

def hanoi(n, source, helper, target):
    """
    n      : 盘子数量
    source : 起点柱
    helper : 辅助柱
    target : 目标柱
    """
    if n == 1:                                    # 终止条件
        print(f"{source} -> {target}")
        return
    hanoi(n - 1, source, target, helper)          # ① n-1 个：A→B，借助 C
    print(f"{source} -> {target}")                # ② 最大盘：A→C
    hanoi(n - 1, helper, source, target)          # ③ n-1 个：B→C，借助 A