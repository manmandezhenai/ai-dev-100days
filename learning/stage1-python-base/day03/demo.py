"""Day03 列表与元组常用操作示例代码"""
# ====================== 知识点演示区 ======================
# 1. 列表基础定义与索引切片
print("\n===== 1. 列表基础定义与索引切片 =====")
num_list = [10, 20, 30, 40, 50, 60]
print(f"原始列表：{num_list}")
print(f"正向索引第2个元素：{num_list[1]}")
print(f"反向索引最后1个元素：{num_list[-1]}")
print(f"切片[1:4]：{num_list[1:4]}")
print(f"切片[::2]步长2：{num_list[::2]}")
print(f"反向切片反转列表：{num_list[::-1]}")

# 2. 列表增删改查常用方法
print("\n===== 2. 列表增删改查常用方法 =====")
fruit_list = ["苹果", "香蕉", "橙子"]
print(f"初始列表：{fruit_list}")

# 新增
fruit_list.append("葡萄")
print(f"append追加后：{fruit_list}")
fruit_list.extend(["芒果", "西瓜"])
print(f"extend批量追加后：{fruit_list}")
fruit_list.insert(2, "草莓")
print(f"insert插入后：{fruit_list}")

# 删除
fruit_list.remove("香蕉")
print(f"remove删除香蕉后：{fruit_list}")
pop_item = fruit_list.pop()
print(f"pop删除末尾元素：{pop_item}，删除后：{fruit_list}")

# 查询统计
print(f"橙子的索引：{fruit_list.index('橙子')}")
print(f"苹果出现次数：{fruit_list.count('苹果')}")

# 排序
num_demo = [3, 1, 4, 2, 5]
num_demo.sort()
print(f"sort升序排序后：{num_demo}")
num_demo.reverse()
print(f"reverse反转后：{num_demo}")

# 3. 列表三种遍历方式
print("\n===== 3. 列表三种遍历方式 =====")
name_list = ["张三", "李四", "王五"]

print("方式1：遍历元素")
for name in name_list:
    print(f"- {name}")

print("\n方式2：遍历索引")
for i in range(len(name_list)):
    print(f"  索引{i}：{name_list[i]}")

print("\n方式3：enumerate同时遍历索引与元素")
for idx, name in enumerate(name_list):
    print(f"  序号{idx + 1}：{name}")

# 4. 元组基础与不可变性验证
print("\n===== 4. 元组基础与不可变性验证 =====")
info_tuple = ("张三", 22, 1.75)
print(f"元组内容：{info_tuple}")
print(f"元组索引0：{info_tuple[0]}")
print(f"元素切片[1:]：{info_tuple[1:]}")
print(f"年龄出现次数：{info_tuple.count(22)}")

# 元组嵌套列表的可变性
nest_tuple = (1, 2, ["a", "b"])
print(f"嵌套元组原始：{nest_tuple}")
nest_tuple[2].append("c")
print(f"修改内部列表后：{nest_tuple}")

# 5. sort与sorted效果对比
print("\n===== 5. sort与sorted效果对比 =====")
list1 = [5, 2, 4, 1, 3]
list2 = [5, 2, 4, 1, 3]

list1.sort()
print(f"list1.sort()后，原列表：{list1}")

new_list = sorted(list2, reverse=True)
print(f"sorted(list2)返回新列表：{new_list}")
print(f"sorted后原列表list2不变：{list2}")


# ====================== 综合练习区 ======================
def student_score_manager():
    """
    学生成绩管理练习：
    实现成绩录入、添加、修改、排序、统计平均分功能，串联列表核心操作
    """
    print("\n===== 综合练习：学生成绩管理 =====")
    scores = [85, 92, 78, 90, 88]
    print(f"初始成绩列表：{scores}")

    # 1. 添加新成绩
    scores.append(76)
    scores.extend([95, 81])
    print(f"添加成绩后：{scores}")

    # 2. 修改指定索引成绩
    scores[2] = 80
    print(f"修改索引2的成绩后：{scores}")

    # 3. 统计信息
    max_score = max(scores)
    min_score = min(scores)
    avg_score = sum(scores) / len(scores)
    print(f"最高分：{max_score}，最低分：{min_score}，平均分：{avg_score}")

    # 4. 降序排序
    scores.sort(reverse=True)
    print(f"降序排序后：{scores}")

    # 5. 遍历输出排名
    print("\n成绩排名：")
    for rank, score in enumerate(scores, start=1):
        print(f"  第{rank}名：{score}分")


if __name__ == '__main__':
    student_score_manager()
