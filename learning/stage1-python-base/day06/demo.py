"""Day06 函数定义、参数类型与返回值示例代码"""
# ====================== 知识点演示区 ======================
# 1. 函数基础定义与调用
print("\n===== 1. 函数基础定义与调用 =====")


def greet(name):
    """向指定用户打招呼"""
    return f"你好，{name}!"


print(greet("张三"))

# 2. 四类参数用法演示
print("\n===== 2. 四类参数用法演示 =====")


# 位置参数
def add(a, b):
    return a + b


print(f"位置参数 add(2, 3)：{add(2, 3)}")


# 默认参数
def power(base, exp=2):
    return base ** exp


print(f"默认参数 power(3)：{power(3)}")
print(f"传参覆盖默认值 power(3, 3)：{power(3, 3)}")


# 关键字参数
def student_info(name, age, major):
    return f"姓名：{name}，年龄：{age}，专业：{major}"


print(f"关键字参数调用：{student_info(age=22, name='李四', major='计算机')}")


# 可变位置参数 *args
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


print(f"可变位置参数求和：{sum_numbers(1, 2, 3, 4, 5)}")


# 可变关键字参数 **kwargs
def print_config(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key}：{value}")


print("\n可变关键字参数配置")
print_config(host="localhost", port=3306, user="root")

# 3. 单返回值与多返回值
print("\n===== 3. 单返回值与多返回值 =====")


def get_circle_info(radius):
    """根据半径计算圆的周长和面积"""
    pi = 3.14159
    perimeter = 2 * pi * radius
    area = pi * radius ** 2
    return perimeter, area


p, a = get_circle_info(5)
print(f"半径5的圆，周长={p:.2f}，面积={a:.2f}")


# 无return默认返回None
def no_return_func():
    print("执行函数，无返回值")


result = no_return_func()
print(f"无return函数返回值：{result}")

# 4. 文档注释与作用域
print("\n===== 4. 文档注释与作用域 =====")
print(f"greet函数文档注释：{greet.__doc__}")

global_count = 10


def modify_global():
    global global_count
    global_count = 20
    print(f"函数内修改后的全局变量：{global_count}")


modify_global()
print(f"函数外全局变量值：{global_count}")


# ====================== 综合练习区 ======================
def score_statistics(*scores, pass_line=60):
    """
    学生成绩统计函数
    :param scores: 可变位置参数，接收多个成绩数值
    :param pass_line: 默认参数，及格分数线，默认60分
    :return: 最高分、最低分、平均分、及格人数，四个返回值
    """
    if not scores:
        return 0, 0, 0, 0
    max_score = max(scores)
    min_score = min(scores)
    avg_score = sum(scores) / len(scores)
    pass_count = 0
    for score in scores:
        if score >= pass_line:
            pass_count += 1
    return max_score, min_score, avg_score, pass_count


if __name__ == "__main__":
    print("\n===== 综合练习：成绩统计 =====")
    max_s, min_s, avg_s, pass_num = score_statistics(85, 92, 78, 59, 88, 60, 95)
    print(f"最高分：{max_s}")
    print(f"最低分：{min_s}")
    print(f"平均分：{avg_s:.1f}")
    print(f"及格人数：{pass_num}人")

    # 测试自定义及格线
    print("\n自定义及格线70分统计：")
    _, _, _, pass_num2 = score_statistics(85, 92, 78, 59, 88, 60, 95, pass_line=70)
    print(f"70分以上人数：{pass_num2}")
