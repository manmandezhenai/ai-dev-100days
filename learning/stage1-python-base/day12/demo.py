"""Day12 常用魔法方法与类高级用法示例代码"""
# ====================== 知识点演示区 ======================
# 1. 常用内置魔法方法
print("\n===== 1. 常用内置魔法方法 =====")


class StudentList:
    def __init__(self, students):
        self.students = students

    def __str__(self):
        return f"学生列表：共{len(self.students)}人，包含{self.students}"

    def __repr__(self):
        return f"StudentList({self.students!r})"

    def __len__(self):
        return len(self.students)

    def __call__(self, name):
        return name in self.students


stu_list = StudentList(["张三", "李四", "王五"])
print(f"str()输出：{str(stu_list)}")
print(f"repr()输出：{repr(stu_list)}")
print(f"len()长度：{len(stu_list)}")
print(f"实例调用判断是否存在：{stu_list('李四')}")

# 2. @property属性装饰器
print("\n===== 2. @property属性装饰器 =====")


class Rectangle:
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("宽度必须大于0")
        self.__width = value

    @property
    def area(self):
        """只读属性：计算面积"""
        return self.__width * self.__height


rect = Rectangle(4, 5)
print(f"宽度：{rect.width}，面积：{rect.area}")
rect.width = 6
print(f"修改宽度后面积：{rect.area}")

# 3. 类方法与静态方法
print("\n===== 3. 类方法与静态方法 =====")


class DateUtils:
    default_format = "%Y-%m-%d"  # 类属性

    @classmethod
    def set_default_format(cls, fmt):
        cls.default_format = fmt

    @classmethod
    def from_string(cls, date_str):
        """工厂类方法，从字符串创建日期"""
        year, month, day = map(int, date_str.split("-"))
        return year, month, day

    @staticmethod
    def is_leap_year(year):
        """静态方法：判断闰年"""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


print(f"默认日期格式：{DateUtils.default_format}")
DateUtils.set_default_format("%Y/%m/%d")
print(f"修改后格式：{DateUtils.default_format}")
print(f"2024是否闰年：{DateUtils.is_leap_year(2024)}")
print(f"字符串转日期：{DateUtils.from_string('2024-01-15')}")


# ====================== 综合练习区 ======================
class ShoppingCart:
    """购物车类：串联魔法方法、property、类方法的综合封装"""
    cart_count = 0  # 类属性：总购物车数量

    def __init__(self, owner):
        self.owner = owner
        self.__items = {}  # 私有属性：商品字典（商品名：数量）
        ShoppingCart.cart_count += 1

    def __str__(self):
        return f"{self.owner}的购物车，共{len(self)}件商品"

    def __len__(self):
        return sum(self.__items.values())

    def __call__(self):
        """调用实例直接返回商品清单"""
        return self.__items.copy()

    @property
    def total_count(self):
        """只读属性，商品总数量"""
        return sum(self.__items.values())

    def add_item(self, name, count=1):
        """添加商品"""
        if count <= 0:
            raise ValueError("添加数量必须大于0")
        self.__items[name] = self.__items.get(name, 0) + count

    def remove_item(self, name, count=1):
        """移除商品"""
        if name not in self.__items:
            return False
        self.__items[name] -= count
        if self.__items[name] <= 0:
            del self.__items[name]
        return True

    @classmethod
    def create_empty_cart(cls, owner):
        """类方法：工厂方式创建空购物车"""
        return cls(owner)

    @staticmethod

    def calc_unit_price(price, discount):
        """静态方法：计算折后单价"""
        return round(price * discount, 2)


def shopping_cart_demo():
    """购物车综合功能演示"""
    print("\n===== 综合练习：购物车封装演示 =====")
    cart = ShoppingCart.create_empty_cart("张三")
    cart.add_item("键盘", 1)
    cart.add_item("鼠标", 2)
    cart.add_item("显示器", 1)

    print(cart)
    print(f"商品总数量：{cart.total_count}")
    print(f"len()获取长度：{len(cart)}")
    print(f"调用实例获取商品：{cart()}")

    cart.remove_item("鼠标", 1)
    print(f"移除1个鼠标后：{cart()}")

    print(f"原价100元8折后单价：{ShoppingCart.calc_unit_price(100, 0.8)}元")
    print(f"当前总购物车数量：{ShoppingCart.cart_count}")


if __name__ == "__main__":
    shopping_cart_demo()
