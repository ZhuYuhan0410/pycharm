print("欢迎来到黑马游乐园，儿童免费，成人收费")
print("请输入您的年纪：")
age = input()
#记得将age（str类型）转换为int
if int(age) < 18:
    print("您未成年 享受免费入园！")