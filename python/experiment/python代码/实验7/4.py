class Book:
    """图书类：演示 __str__ 和 __repr__"""
    
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """面向用户：print() / str() 调用"""
        return f"《{self.title}》—— {self.author}"
    
    def __repr__(self):
        """面向开发者：repr() / 交互式环境 / 容器显示调用"""
        return f"Book(title={self.title!r}, author={self.author!r}, pages={self.pages})"


book = Book("Python编程", "张三", 350)
print("str()  →", str(book))      # 调用 __str__
print("repr() →", repr(book))     # 调用 __repr__
print("print  →", book)           # print 优先用 __str__
print("列表   →", [book])         # 列表内显示用 __repr__