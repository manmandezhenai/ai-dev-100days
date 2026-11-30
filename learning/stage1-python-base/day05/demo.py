"""Day05 分支循环结构与综合逻辑示例代码"""
import random

# ====================== 知识点演示区 ======================
# 1. if-elif-else多分支判断
print("\n===== 1. if-elif-else多分支判断 =====")
score = 78
if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"
print(f"分数{score}，对应等级：{grade}")

# 多条件组合运算
age = 20
has_id_card = True
if age >= 18 and has_id_card:
    print("身份校验通过，允许入场")
else:
    print("身份校验不通过")

# 2. for循环常用遍历方式
print("\n===== 2. for循环常用遍历方式 =====")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print("遍历列表元素：")
for fruit in fruits:
    print(f"- {fruit}")

print("\nrange生成数字序列：")
for i in range(1, 6):
    print(f"  第{i}轮循环")

print("\nenumerate获取索引与元素：")
for index, fruit in enumerate(fruits, start=1):
    print(f"  {index}. {fruit}")

# 3. while循环基础
print("\n===== 3. while循环基础 =====")
count = 1
while count <= 3:
    print(f"当前计数：{count}")
    count += 1

# 4. break与continue效果演示
print("\n===== 4. break与continue效果演示 =====")
print("break演示（遇到3终止整个循环）：")
for i in range(1, 6):
    if i == 3:
        break
    print(f"  当前数字：{i}")

print("\ncontinue演示（跳过数字3）：")
for i in range(1, 6):
    if i == 3:
        continue
    print(f"  当前数字：{i}")

# 5. 循环嵌套示例
print("\n===== 5. 循环嵌套示例 =====")
print("九九乘法表前3行：")
for i in range(1, 4):
    for j in range(1, i + 1):
        print(f"{j} x {i} = {i * j}", end="\t")
    print()


# ====================== 综合练习区 ======================
def guess_number_game():
    """
    猜数字游戏：串联分支判断、while循环、break、continue与输入校验逻辑
    系统生成1-100随机数，用户循环猜测，提示偏大/偏小，猜对后统计次数
    """
    target_num = random.randint(1, 100)
    guess_count = 0
    print("\n===== 综合练习：猜数字游戏 =====")
    print("系统已生成1-100之间的随机整数，开始猜测吧！")

    while True:
        user_input = input("请输入你猜的数字：")
        # 输入合法性校验
        if not user_input.isdigit():
            print("输入无效，请输入正整数！")
            continue

        guess = int(user_input)
        guess_count += 1

        if guess == target_num:
            print(f"恭喜猜对！答案是{target_num}，你总共猜了{guess_count}次")
            break
        elif guess > target_num:
            print("猜大了，再小一点")
        else:
            print("猜小了，再大一点")


if __name__ == "__main__":
    guess_number_game()
