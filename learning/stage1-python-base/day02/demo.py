"""Day02 变量、基础数据类型与输入输出示例代码"""
# ====================== 知识点演示区 ======================
# 1. 变量定义与命名规范
print("\n===== 1. 变量定义与命名规范 =====")
user_name = "张三"
user_age = 22
is_student = True
print(f"姓名：{user_name}，年龄：{user_age}，是否学生：{is_student}")

# 多变量同时赋值
a, b, c = 10, 3.14, "hello"
print(f"多变量赋值结果：a={a}, b={b}, c={c}")

# 2. 四大基础数据类型
print("\n===== 2. 四大基础数据类型 =====")
int_num = 100
float_num = 59.9
str_text = "Python基础学习"
bool_flag = False
print(f"整型：{int_num}，数据类型：{type(int_num)}")
print(f"浮点型：{float_num}，数据类型：{type(float_num)}")
print(f"字符串：{str_text}，数据类型：{type(str_text)}")
print(f"布尔型：{bool_flag}，数据类型：{type(bool_flag)}")

# 3. 常用类型转换
print("\n===== 3. 常用类型转换 =====")
# 字符串转整数
age_str = "25"
age_int = int(age_str)
print(f"字符串转整数：{repr(age_str)} → {age_int}，类型：{type(age_int)}")

# 整型转浮点型
height_int = 175
height_float = float(height_int)
print(f"整型转浮点型：{height_int} → {height_float}，类型：{type(height_float)}")

# 数值转字符串
num = 1234
num_str = str(num)
print(f"数值转字符串：{num} → {repr(num_str)}，类型：{type(num_str)}")

# 布尔值转换规则
print(f"空字符串转布尔值：{bool('')}")
print(f"数字0转布尔值：{bool(0)}")
print(f"非空字符串转布尔值：{bool('test')}")

# 4. 格式化输出
print("\n===== 4. 格式化输出 =====")
name = "李四"
score = 89.56
# f-string格式化
print(f"学生姓名：{name}，考试成绩：{score:.1f}分")
# 多参数普通输出
print("姓名", name, "成绩", score)

# 5. 输入处理说明
print("\n===== 5. 输入接收与类型处理 =====")
print("提示：input()函数默认返回字符串，数值运算前必须整型类型转换")
num1 = float(input("请输入第一个数："))
num2 = float(input("请输入第二个数："))
print(f"两数之和：{num1 + num2}")


# ====================== 综合练习区 ======================
def personal_info_collect():
    """
    个人信息录入练习：接收用户输入的姓名、年龄、身高，
    转换对应数据类型后，格式化输出完整个人信息卡片
    """
    print("\n===== 综合练习：个人信息录入 =====")
    # 接收用户输入
    name = input("请输入您的姓名：")
    age_str = input("请输入您的年龄：")
    height_str = input("请输入您的身高（cm）：")

    # 数据类型转换
    age = int(age_str)
    height = float(height_str)
    is_adult = age >= 18

    # 格式化输出信息卡片
    print("\n===== 个人信息卡片 =====")
    print(f"姓名：{name}")
    print(f"年龄：{age}岁")
    print(f"身高：{height}cm")
    print(f"是否成年：{is_adult}")


if __name__ == "__main__":
    personal_info_collect()
