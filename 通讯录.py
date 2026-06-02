contacts={}
while True:
    print("1.添加联系人")
    print("2.查找联系人")
    print("3.删除联系人")
    print("4.退出小程序")

    choice=int(input("请输入功能编号:"))

    if choice==1:
        name=input("请输入你要添加联系人姓名：")
        tel=input("请输入ta的电话号码：")
        contacts[name]=tel
        print("添加成功！")
        print("现在你拥有的联系人：")
        print(contacts)

    elif choice==2:
        obj=input("请输入你要查找的联系人：")
        if obj in contacts:
            print("ta的电话号码是：",contacts.get(obj))
        else:
            print("ta不是你的联系人！")

    elif choice==3:
        del_name=input("请输入你要删除的联系人：")
        if del_name in contacts:
            contacts.pop(del_name)
            print("已删除！")
            print("剩下的联系人有：")
            print(contacts)
        else:
            print("ta不是你的联系人")
            print("剩下的联系人有：")
            print(contacts)

    elif choice==4:
        break

    else:
        print("输入错误的数字了哦~")        