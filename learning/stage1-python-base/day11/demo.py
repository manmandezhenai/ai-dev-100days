"""Day11 继承、多态与封装特性示例代码"""
# ====================== 知识点演示区 ======================
# 1. 单继承基础
print("\n===== 1. 单继承基础 =====")


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name}在吃东西")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} 汪汪叫")


dog = Dog("旺财")
dog.eat()
dog.bark()

# 2. super()调用父类方法
print("\n===== 2. super()调用父类方法 =====")


class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def show_info(self):
        super().eat()
        print(f"{self.name} 是 {self.color} 的")


cat = Cat("咪咪", "橘色")
cat.show_info()

# 3. 方法重写与多态
print("\n===== 3. 方法重写与多态 =====")


class Bird(Animal):
    def eat(self):
        print(f"{self.name} 啄着吃谷物")


class Fish(Animal):
    def eat(self):
        print(f"{self.name} 吞吃鱼食")


def feed_animals(animal_list):
    for animal in animal_list:
        animal.eat()


# 调用
bird = Bird("小鸟")
fish = Fish("金鱼")
feed_animals([bird, fish])

# 4. 私有属性与封装
print("\n===== 4. 私有属性与封装 =====")


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # 私有属性

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False


account = BankAccount(1000)
print(f"账户余额：{account.get_balance()}")
account.deposit(500)
print(f"存款后余额：{account.get_balance()}")

# 5. 多继承基础
print("\n===== 5. 多继承基础 =====")


class RunMixin:
    def run(self):
        print(f"{self.name} 正在奔跑")


class SwimMixin:
    def swim(self):
        print(f"{self.name} 正在游泳")


class Duck(Animal, RunMixin, SwimMixin):
    pass


duck = Duck("唐老鸭")
duck.run()
duck.swim()


# ====================== 综合练习区 ======================
class Employee:
    """员工基类"""

    def __init__(self, emp_id, name, base_salary):
        self.emp_id = emp_id
        self.name = name
        self._base_salary = base_salary

    def work(self):
        print(f"员工{self.name}正在工作")

    def get_salary(self):
        return self._base_salary


class Developer(Employee):
    """开发人员子类"""

    def __init__(self, emp_id, name, base_salary, skill):
        super().__init__(emp_id, name, base_salary)
        self.skill = skill

    def work(self):
        print(f"开发工程师{self.name}正在使用{self.skill}编写代码")

    def get_salary(self):
        return self._base_salary + 2000  # 岗位津贴


class Manager(Employee):
    """经理子类"""

    def __init__(self, emp_id, name, base_salary, department):
        super().__init__(emp_id, name, base_salary)
        self.department = department

    def work(self):
        print(f"{self.department}经理{self.name}正在管理团队")

    def get_salary(self):
        return self._base_salary + 5000  # 管理津贴


def hr_department_demo():
    """人事部门综合练习：多态统一管理不同类型员工"""
    print("\n===== 综合练习：员工薪资与工作统计 =====")
    emp_list = [
        Developer("D001", "张三", 8000, "Python"),
        Developer("D002", "李四", 8500, "Java"),
        Manager("M001", "王五", 12000, "技术部")
    ]

    print("员工工作状态：")
    for emp in emp_list:
        emp.work()

    print("\n员工薪资统计：")
    total_salary = 0
    for emp in emp_list:
        salary = emp.get_salary()
        total_salary += salary
        print(f"  {emp.name} 月薪：{salary}元")
    print(f"本月薪资总支出：{total_salary}元")


if __name__ == "__main__":
    hr_department_demo()
