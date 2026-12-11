class Animal:
    """父类"""
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        """父类方法，将被各子类重写"""
        return "……（某种声音）"


class Dog(Animal):
    def speak(self):
        return f"{self.name}：汪汪汪！"


class Cat(Animal):
    def speak(self):
        return f"{self.name}：喵喵喵～"


class Cow(Animal):
    def speak(self):
        return f"{self.name}：哞哞哞～"


class Duck(Animal):
    def speak(self):
        return f"{self.name}：嘎嘎嘎！"


# ============ 多态测试 ============
print("=" * 45)
print("多态演示：同一方法名 speak()")
print("=" * 45)

animals = [
    Dog("旺财"),
    Cat("咪咪"),
    Cow("大黄"),
    Duck("唐老鸭"),
]

# 关键点：统一通过父类接口调用 speak()
for animal in animals:
    print(animal.speak())