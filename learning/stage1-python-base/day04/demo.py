"""Day04 字典与集合常用操作示例代码"""
# ====================== 知识点演示区 ======================
# 1. 字典基础定义与增删改查
print("\n===== 1. 字典基础定义与增删改查 =====")
student = {"name": "张三", "age": 22, "major": "计算机科学与技术"}
print(f"初始字典：{student}")

# 新增/修改
student["grade"] = "大四"
student["age"] = 23
print(f"新增修改后：{student}")
student.update({"gender": "男", "school": "xx大学"})
print(f"update批量新增后：{student}")

# 删除
pop_value = student.pop("school")
print(f"pop删除school：{pop_value}，删除后：{student}")
del student["gender"]
print(f"del删除gender后：{student}")

# 查询
print(f"get获取name：{student.get('name')}")
print(f"get获取不存在的键：{student.get('score', '无')}")
print(f"所有键：{list(student.keys())}")
print(f"所有值：{list(student.values())}")

# 2. 字典三种遍历方式
print("\n===== 2. 字典三种遍历方式 =====")
book = {"title": "Python入门", "author": "XXX", "price": 59.9}

print("遍历键：")
for key in book:
    print(f"  {key}")

print("\n遍历值：")
for value in book.values():
    print(f"  {value}")

print("\n遍历键值对：")
for key, value in book.items():
    print(f"  {key}: {value}")

# 3. 嵌套字典操作
print("\n===== 3. 嵌套字典操作 =====")
class_info = {
    "class1": {
        "monitor": "李四",
        "count": 35
    },
    "class2": {
        "monitor": "王五",
        "count": 32
    }
}
print(f"class1班长：{class_info['class1']['monitor']}")
class_info['class2']['count'] = 33
print(f"修改后class2人数：{class_info['class2']['count']}")

# 4. 集合基础与去重
print("\n===== 4. 集合基础与去重 =====")
num_list = [1, 2, 2, 3, 3, 3, 4, 5]
unique_set = set(num_list)
print(f"列表去重后集合：{unique_set}")

fruit_set = {"苹果", "香蕉", "橙子"}
fruit_set.add("葡萄")
print(f"add添加后：{fruit_set}")
fruit_set.discard("香蕉")
print(f"discard删除香蕉后：{fruit_set}")

# 5. 集合运算操作
print("\n===== 5. 集合运算操作 =====")
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(f"交集：{set_a & set_b}")
print(f"并集：{set_a | set_b}")
print(f"差集（a-b）：{set_a - set_b}")
print(f"对称差集：{set_a ^ set_b}")


# ====================== 综合练习区 ======================
def employee_info_manager():
    """
    员工信息管理练习：
    使用字典存储员工信息，集合统计部门，实现新增、查询、部门去重统计功能
    """
    print("\n===== 综合练习：员工信息管理 =====")
    employees = {
        "E001": {"name": "张三", "dept": "技术部", "salary": 8000},
        "E002": {"name": "李四", "dept": "产品部", "salary": 7500},
        "E003": {"name": "王五", "dept": "技术部", "salary": 9000}
    }

    # 1. 新增员工
    employees["E004"] = {"name": "超六", "dept": "运营部", "salary": 7000}
    print(f"新增员工后员工总数：{len(employees)}")

    # 2. 统计所有部门（去重）
    dept_set = set()
    for emp in employees.values():
        dept_set.add(emp["dept"])
    print(f"公司所有部门：{dept_set}，共{len(dept_set)}个部门")

    # 3. 查询指定员工信息
    target_id = "E002"
    if target_id in employees:
        emp = employees[target_id]
        print(f"员工{target_id}信息：姓名 - {emp['name']}，部门 - {emp['dept']}，薪资 - {emp['salary']}")
    else:
        print("员工不存在")

    # 4. 计算技术部平均薪资
    tech_salaries = []
    for emp in employees.values():
        if emp["dept"] == "技术部":
            tech_salaries.append(emp['salary'])
    avg_salary = sum(tech_salaries) / len(tech_salaries)
    print(f"技术部平均薪资：{avg_salary:.1f}元")


if __name__ == "__main__":
    employee_info_manager()
