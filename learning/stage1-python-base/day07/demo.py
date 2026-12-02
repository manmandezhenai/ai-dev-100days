"""Day07 高阶函数、匿名函数与作用域示例代码"""
# ====================== 知识点演示区 ======================
# 1. 高阶函数基础：函数作为参数与返回值
print("\n===== 1. 高阶函数基础 =====")


def calculate(func, a, b):
    """高阶函数，接收运算函数作为参数"""
    return func(a, b)


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


print(f"加法运算：{calculate(add, 3, 5)}")
print(f"乘法运算：{calculate(multiply, 3, 5)}")


# 函数作为返回值
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


counter1 = make_counter()
print(f"计数器调用1：{counter1()}")
print(f"计数器调用2：{counter1()}")

# 2. lambda匿名函数用法
print("\n===== 2. lambda匿名函数 =====")
# 基础用法
square = lambda x: x ** 2
print(f"平方计算：{square(4)}")

# 多参数lambda
get_full_name = lambda first, last: f"{first} {last}"
print(f"姓名拼接：{get_full_name('张', '三')}")

# 3. 内置高阶函数 map / filter / sorted
print("\n===== 3. 内置高阶函数 =====")
num_list = [1, 2, 3, 4, 5]

# map：批量处理元素
squares = list(map(lambda x: x ** 2, num_list))
print(f"map计算平方：{squares}")

# filter：筛选符合条件元素
even_nums = list(filter(lambda x: x % 2 == 0, num_list))
print(f"filter筛选偶数：{even_nums}")

# sorted：按规则排序
students = [("张三", 85), ("李四", 92), ("王五", 78)]
sorted_by_score = sorted(students, key=lambda x: x[1], reverse=True)
print(f"sorted按分数降序：{sorted_by_score}")

# 4. 作用域与global/nonlocal
print("\n===== 4. 作用域规则 =====")
global_var = 100


def modify_global():
    global global_var
    global_var = 200
    print(f"函数内修改后全局变量：{global_var}")


modify_global()
print(f"函数外全局变量：{global_var}")


# nonlocal演示
def outer():
    outer_var = "外层初始值"

    def inner():
        nonlocal outer_var
        outer_var = "内层修改后的值"

    inner()
    print(f"外层变量最终值：{outer_var}")


outer()

# 5. 闭包基础用法
print("\n===== 5. 闭包基础用法 =====")


def make_prefix(prefix):
    def add_prefix(text):
        return f"[{prefix}] {text}"

    return add_prefix


info_prefix = make_prefix("INFO")
error_prefix = make_prefix("ERROR")
print(info_prefix("系统启动成功"))
print(error_prefix("连接超时"))


# ====================== 综合练习区 ======================
def student_data_process():
    """
    学生数据处理综合练习：
    使用map、filter、sorted与lambda完成成绩筛选、转换、排序全流程
    """
    print("\n===== 综合练习：学生数据处理 =====")
    # 原始数据：(姓名, 分数, 班级)
    students = [
        ("张三", 85, "一班"),
        ("李四", 92, "二班"),
        ("王五", 76, "一班"),
        ("赵六", 88, "二班"),
        ("钱七", 59, "一班"),
        ("孙八", 95, "二班")
    ]

    # 1. 筛选处一班的学生
    class1_students = list(filter(lambda stu: stu[2] == "一班", students))
    print(f"一班学生名单：{class1_students}")

    # 2. 提取所有学生的姓名与分数，转换为字典格式
    score_dictr = dict(map(lambda stu: (stu[0], stu[1]), students))
    print(f"学生成绩字典：{score_dictr}")

    # 3. 按分数从高到低排序
    sorted_students = sorted(students, key=lambda stu: stu[1], reverse=True)
    print(f"\n按分数降序排序：")
    for rank, stu in enumerate(sorted_students, start=1):
        print(f"  第{rank}名：{stu[0]} - {stu[1]}分")

    # 4. 统计及格人数
    pass_count = len(list(filter(lambda stu: stu[1] >= 60, students)))
    print(f"\n及格总人数：{pass_count}人")


if __name__ == "__main__":
    student_data_process()
