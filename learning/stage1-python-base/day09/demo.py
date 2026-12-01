"""Day09 模块导入、包结构与第三方库管理示例代码"""
import sys
import math
from math import sqrt, pi
from random import randint as randint_int

# ====================== 知识点演示区 ======================
# 1. 多种模块导入方式
print("\n===== 1. 多种模块导入方式 =====")
# 完整导入模块调用
print(f"import math 计算平方根：{math.sqrt(25)}")

# 指定成员导入调用
print(f"from math import sqrt 计算：{sqrt(16)}")
print(f"from math import pi 圆周率：{pi}")

# 别名导入调用
print(f"random_int 生成1-100随机数：{randint_int(1, 100)}")

# 2. 模块搜索路径查看
print("\n===== 2. 模块搜索路径 =====")
print("sys.path 前3条搜索路径：")
for path in sys.path[:3]:
    print(f"  - {path}")

# 3. 导入顺序规范演示
print("\n===== 3. 标准导入顺序规范 =====")
print("第一组：Python标准库")
print("  import os")
print("  import json")
print("第二组：第三方库")
print("  import pandas as pd")
print("  import requests")
print("第三组：本地自定义模块")
print("  from utils import file_helper")


# ====================== 综合练习区 ======================
def check_dependency(package_name):
    """
    检查指定第三方库是否已安装
    :param package_name: 库名称字符串
    :return: 元组(是否安装, 版本号/提示信息)
    """
    try:
        module = __import__(package_name)
        version = getattr(module, '__version__', "无版本信息")
        return True, version
    except ImportError:
        return False, "未安装该依赖"


def dependency_check_demo():
    """依赖检查综合练习：批量校验常用库的安装状态"""
    print("\n===== 综合练习：依赖状态批量校验 =====")
    check_list = ["math", "random", "pandas", "requests", "os"]
    for pkg in check_list:
        is_installed, info = check_dependency(pkg)
        status = "✅ 已安装" if is_installed else "❌ 未安装"
        print(f"  {pkg:<10} {status} - {info}")


if __name__ == "__main__":
    dependency_check_demo()
