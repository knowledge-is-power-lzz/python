from datetime import datetime, timedelta


# ==================== 1. 图书类 ====================
class Book:
    """图书类：封装图书信息与借阅状态"""
    
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.__available = True       # 私有：是否可借
        self.__borrower = None        # 私有：借阅者
        self.__due_date = None        # 私有：应还日期
    
    @property
    def available(self):
        return self.__available
    
    @property
    def borrower(self):
        return self.__borrower
    
    def borrow(self, user, days=30):
        """借出图书"""
        if not self.__available:
            return False
        self.__available = False
        self.__borrower = user
        self.__due_date = datetime.now() + timedelta(days=days)
        return True
    
    def return_book(self):
        """归还图书"""
        if self.__available:
            return False
        self.__available = True
        self.__borrower = None
        self.__due_date = None
        return True
    
    def __str__(self):
        status = "可借" if self.__available else f"已借出（{self.__borrower.name}）"
        return f"《{self.title}》- {self.author} [{status}]"
    
    def __repr__(self):
        return f"Book({self.isbn!r}, {self.title!r})"
    
    def __eq__(self, other):
        return isinstance(other, Book) and self.isbn == other.isbn
    
    def __hash__(self):
        return hash(self.isbn)


# ==================== 2. 用户类（父类 + 多态）====================
class User:
    """用户父类"""
    
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []
    
    def max_books(self):
        """可借数量（子类重写，体现多态）"""
        return 0
    
    def can_borrow(self):
        return len(self.borrowed_books) < self.max_books()
    
    def __str__(self):
        return (f"{self.role()} {self.name}({self.user_id}) "
                f"已借 {len(self.borrowed_books)}/{self.max_books()} 本")
    
    def role(self):
        return "用户"


class Student(User):
    """学生：最多借 3 本"""
    
    def max_books(self):
        return 3
    
    def role(self):
        return "学生"


class Teacher(User):
    """教师：最多借 5 本"""
    
    def max_books(self):
        return 5
    
    def role(self):
        return "教师"


# ==================== 3. 图书馆类 ====================
class Library:
    """图书馆：管理图书与用户的核心类"""
    
    def __init__(self, name):
        self.name = name
        self.books = {}       # isbn -> Book
        self.users = {}       # user_id -> User
    
    # ---------- 管理 ----------
    def add_book(self, book):
        if book.isbn in self.books:
            print(f"⚠️ 图书 {book.isbn} 已存在")
            return False
        self.books[book.isbn] = book
        print(f"✅ 已入库：{book}")
        return True
    
    def register_user(self, user):
        if user.user_id in self.users:
            print(f"⚠️ 用户 {user.user_id} 已存在")
            return False
        self.users[user.user_id] = user
        print(f"✅ 已注册：{user}")
        return True
    
    # ---------- 借还 ----------
    def borrow(self, user_id, isbn):
        user = self.users.get(user_id)
        book = self.books.get(isbn)
        
        if not user:
            print(f"❌ 用户 {user_id} 不存在")
            return False
        if not book:
            print(f"❌ 图书 {isbn} 不存在")
            return False
        if not book.available:
            print(f"❌ 《{book.title}》已被借出")
            return False
        if not user.can_borrow():
            print(f"❌ {user.name} 借书已达上限（{user.max_books()} 本）")
            return False
        
        book.borrow(user)
        user.borrowed_books.append(book)
        print(f"📖 {user.name} 借阅《{book.title}》成功")
        return True
    
    def return_book(self, user_id, isbn):
        user = self.users.get(user_id)
        book = self.books.get(isbn)
        
        if not user or not book:
            print("❌ 用户或图书不存在")
            return False
        if book.borrower != user:
            print(f"❌ 《{book.title}》不是 {user.name} 借的")
            return False
        
        book.return_book()
        user.borrowed_books.remove(book)
        print(f"📚 {user.name} 归还《{book.title}》成功")
        return True
    
    # ---------- 查询 ----------
    def show_books(self):
        print(f"\n📚 {self.name} 图书列表（共 {len(self.books)} 本）")
        for book in self.books.values():
            print(f"   {book}")
    
    def show_users(self):
        print(f"\n👥 用户列表（共 {len(self.users)} 人）")
        for user in self.users.values():
            print(f"   {user}")
    
    # ---------- 特殊方法 ----------
    def __len__(self):
        return len(self.books)
    
    def __str__(self):
        return f"Library({self.name}, 图书 {len(self.books)} 本, 用户 {len(self.users)} 人)"


# ==================== 4. 测试运行 ====================
if __name__ == "__main__":
    print("=" * 50)
    print("📖 小型图书管理系统")
    print("=" * 50)
    
    # 创建图书馆
    lib = Library("阳光图书馆")
    
    # 添加图书
    print("\n--- 添加图书 ---")
    lib.add_book(Book("1001", "Python编程", "张三"))
    lib.add_book(Book("1002", "数据结构", "李四"))
    lib.add_book(Book("1003", "算法导论", "王五"))
    lib.add_book(Book("1004", "操作系统", "赵六"))
    
    # 注册用户
    print("\n--- 注册用户 ---")
    lib.register_user(Student("S01", "小明"))
    lib.register_user(Student("S02", "小红"))
    lib.register_user(Teacher("T01", "王老师"))
    
    # 借书
    print("\n--- 借书测试 ---")
    lib.borrow("S01", "1001")
    lib.borrow("S01", "1002")
    lib.borrow("S01", "1003")
    lib.borrow("S01", "1004")   # 超过学生上限 3 本
    lib.borrow("T01", "1004")   # 教师可借
    lib.borrow("S02", "1001")   # 已被借出
    
    # 查询
    lib.show_books()
    lib.show_users()
    
    # 还书
    print("\n--- 还书测试 ---")
    lib.return_book("S01", "1001")
    lib.return_book("S02", "1001")   # 不是 S02 借的
    lib.borrow("S02", "1001")        # 现在可借
    
    # 特殊方法测试
    print("\n--- 特殊方法测试 ---")
    print(f"len(lib)  = {len(lib)}")
    print(f"str(lib)  = {lib}")
    
    # 多态演示
    print("\n--- 多态：不同用户借书上限 ---")
    for user in lib.users.values():
        print(f"   {user.role()} {user.name} 最多可借 {user.max_books()} 本")