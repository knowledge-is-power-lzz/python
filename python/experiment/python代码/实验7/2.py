class Animal:
    """父类：动物"""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        """父类方法：叫声（被子类重写）"""
        return "……（某种声音）"
    
    def eat(self):
        """父类方法：吃东西（子类可继承直接使用）"""
        return f"{self.name} 正在吃东西"
    
    def info(self):
        """显示信息（子类可重写）"""
        return f"我是 {self.name}，今年 {self.age} 岁"
    
    def __str__(self):
        return f"{self.__class__.__name__}(name={self.name}, age={self.age})"


class Dog(Animal):
    """子类：狗"""
    
    def __init__(self, name, age, breed):
        # 调用父类构造方法
        super().__init__(name, age)
        self.breed = breed  # 子类新增属性
    
    # 方法重写
    def speak(self):
        return f"{self.name}：汪汪汪！"
    
    # 方法重写 + 调用父类方法
    def info(self):
        parent_info = super().info()  # 复用父类逻辑
        return f"{parent_info}，品种是 {self.breed}"
    
    # 子类新增方法
    def fetch(self):
        return f"{self.name} 去捡球了"


class Cat(Animal):
    """子类：猫"""
    
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color
    
    def speak(self):
        return f"{self.name}：喵喵喵～"
    
    def info(self):
        return f"{super().info()}，毛色是 {self.color}"


class Bird(Animal):
    """子类：鸟"""
    
    def __init__(self, name, age, can_fly=True):
        super().__init__(name, age)
        self.can_fly = can_fly
    
    def speak(self):
        return f"{self.name}：叽叽喳喳！"
    
    # 重写父类的 eat 方法
    def eat(self):
        return f"{self.name} 在啄食谷物"
    
    def fly(self):
        if self.can_fly:
            return f"{self.name} 展翅高飞！"
        return f"{self.name} 不会飞……"


# ============ 测试 ============
print("=" * 45)
print("测试继承与方法重写")
print("=" * 45)

dog = Dog("旺财", 3, "金毛")
cat = Cat("咪咪", 2, "橘色")
bird = Bird("小黄", 1)

# 调用重写的方法
print(dog.speak())
print(cat.speak())
print(bird.speak())
print()

# 调用重写的 info（内部 super() 复用父类）
print(dog.info())
print(cat.info())
print()

# 调用继承自父类、未重写的方法
print(dog.eat())     # 用父类的
print(bird.eat())    # 用重写后的
print()

# 调用子类特有方法
print(dog.fetch())
print(bird.fly())
print()

# __str__ 继承自父类
print(dog)
print(cat)