def demo(name, age=18, *args, city="北京", **kwargs):
    print("name   =", name)      # 必填位置参数
    print("age    =", age)       # 默认参数
    print("args   =", args)      # 可变位置参数 → 元组
    print("city   =", city)      # 关键字参数（有默认值）
    print("kwargs =", kwargs)    # 可变关键字参数 → 字典

demo("张三", 25, "extra1", "extra2", city="上海", hobby="篮球", score=99)