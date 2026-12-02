"""Day10 类与对象、属性与实例方法示例代码"""
# ====================== 知识点演示区 ======================
# 1. 类基础定义与实例化
print("\n===== 1. 类基础定义与实例化 =====")


class Person:
    """人类基础类"""

    def say_hello(self):
        print("你好，我是一个Person实例")


p1 = Person()
p1.say_hello()
p2 = Person()
print(f"p1和p2是不同实例：{p1 is not p2}")

# 2. 构造方法与实例属性
print("\n===== 2. 构造方法与实例属性 =====")


class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    def introduce(self):
        return f"我是{self.name}，年龄{self.age}，学号{self.student_id}"


stu1 = Student("张三", 20, "2026001")
stu2 = Student("李四", 19, "2026002")
print(stu1.introduce())
print(stu2.introduce())
print(f"stu1姓名：{stu1.name}")

# 3. 类属性共享特性
print("\n===== 3. 类属性共享特性 =====")


class School:
    school_name = "xx大学"  # 类属性

    def __init__(self, student_name):
        self.student_name = student_name


s1 = School("王五")
s2 = School("超六")
print(f"s1所属学校：{s1.school_name}")
print(f"s2所属学校：{s2.school_name}")

# 修改类属性
School.school_name = "YY大学"
print(f"修改类属性后s1学校：{s1.school_name}")
print(f"修改类属性后s2学校：{s2.school_name}")

# 4. 实例方法操作属性
print("\n===== 4. 实例方法操作属性 =====")


class Counter:
    def __init__(self):
        self.count = 0

    def increment(self, step=1):
        self.count += step

    def get_count(self):
        return self.count


counter = Counter()
counter.increment()
counter.increment(5)
print(f"计数器当前值：{counter.get_count()}")


# ====================== 综合练习区 ======================
class Book:
    """图书类：封装图书信息与借阅相关操作"""
    total_books = 0  # 类属性：图书总种类数

    def __init__(self, title, author, stock):
        self.title = title
        self.author = author
        self.stock = stock
        Book.total_books += 1

    def show_info(self):
        """展示图书完整信息"""
        return f"《{self.title}》 作者：{self.author} 库存：{self.stock}本"

    def borrow_book(self, num=1):
        """借阅图书，库存减少，库存不足返回失败"""
        if self.stock >= num:
            self.stock -= num
            return True, f"借阅成功，剩余库存{self.stock}本"
        else:
            return False, f"库存不足，当前仅剩余{self.stock}本"

    def return_book(self, num=1):
        """归还图书，库存增加"""
        self.stock += num
        return f"归还成功，当前库存{self.stock}本"


def book_manager_demo():
    """图书管理综合练习"""
    print("\n===== 综合练习：图书管理系统 =====")
    book1 = Book("Python编程入门", "张三", 5)
    book2 = Book("数据结构基础", "李四", 3)

    print("图书列表：")
    print(f"  {book1.show_info()}")
    print(f"  {book2.show_info()}")
    print(f"图书馆总图书种类：{Book.total_books}种")

    print("\n借阅操作：")
    success, msg = book1.borrow_book(2)
    print(f"  借阅《{book1.title}》2本：{msg}")
    success, msg = book1.borrow_book(4)
    print(f"  借阅《{book1.title}》4本：{msg}")

    print("\n归还操作：")
    print(f"  归还《{book1.title}》1本：{book1.return_book(1)}")
    print(f"  最终库存：{book1.show_info()}")


if __name__ == "__main__":
    book_manager_demo()
