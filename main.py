todo_list = []

while True:
    print("\n=====待办清单=====")
    print("1. 添加任务")
    print("2. 查看全部任务")
    print("3. 删除任务")
    print("0. 退出")
    op = int(input("请输入选项："))

    if op == 1:
        task = input("输入新任务：")
        todo_list.append(task)
        print("添加完毕")
    elif op == 2:
        print("你的任务：")
        for idx, item in enumerate(todo_list):
            print(f"{idx+1}. {item}")
    elif op == 3:
        num = int(input("删除第几项：")) - 1
        if 0 <= num < len(todo_list):
            todo_list.pop(num)
            print("已经删除")
        else:
            print("序号错误")
    elif op == 0:
        print("程序结束")
        break
    else:
        print("无效选项")
