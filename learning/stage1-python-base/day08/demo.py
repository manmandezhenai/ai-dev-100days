"""Day08 异常处理机制与错误捕获示例代码"""
# ====================== 知识点演示区 ======================
# 1. 基础异常捕获
print("\n===== 1. 基础异常捕获 =====")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("捕获到除零异常，除数不能为0")

# 2. 多异常分支捕获
print("\n===== 2. 多异常分支捕获 =====")


def num_convert(input_str):
    try:
        num = int(input_str)
        print(f"转换成功：{num}")
    except ValueError:
        print("值错误：输入内容无法转换为整数")
    except TypeError:
        print("类型错误，输入类型不支持转换")


num_convert("abc")
num_convert(12.5)

# 3. else与finally分支
print("\n===== 3. else与finally分支 =====")


def read_number(input_str):
    try:
        num = int(input_str)
    except ValueError:
        print("转换失败")
        return None
    else:
        print("转换正常完成")
        return num
    finally:
        print("执行finally：转换流程结束")


read_number("123")
read_number("xyz")

# 4. raise主动抛出异常
print("\n===== 4. raise主动抛出异常 =====")


def check_age(age):
    if not isinstance(age, int):
        raise TypeError("年龄必须为整数")
    if age < 0 or age > 100:
        raise ValueError("年龄数值不合法")
    print(f"年龄校验通过：{age}岁")


try:
    check_age(200)
except ValueError as e:
    print(f"捕获到值异常：{e}")

# 5. 常见容器类异常
print("\n===== 5. 常见容器类异常 =====")
test_list = [1, 2, 3]

try:
    print(test_list[5])
except IndexError as e:
    print(f"索引异常：{e}")

test_dict = {"name": "张三"}
try:
    print(test_dict["age"])
except KeyError as e:
    print(f"键异常：{e}")


# ====================== 综合练习区 ======================
def safe_div_calculator():
    """
    安全除法计算器：
    接收用户输入两个数字，计算商值，
    处理输入非法、除零、未知异常，完整演示异常处理全流程
    """
    print("\n===== 综合练习：安全除法计算器 =====")
    try:
        num1 = float(input("请输入被除数："))
        num2 = float(input("请输入除数："))
        result = num1 / num2
    except ValueError:
        print("输入错误：请输入合法的数字")
    except ZeroDivisionError:
        print("计算错误：除数不能为0")
    else:
        print(f"计算成功：{num1} ÷ {num2} = {num1 / num2}")
    finally:
        print("本次计算流程结束")


if __name__ == "__main__":
    safe_div_calculator()
