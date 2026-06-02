F=float(input("请输入华氏温度："))
C=(F-32)*5/9
print("摄氏度为：%.2f"%C)

name=input("请输入商品名称：")
price=float(input("请输入商品单价："))
number=int(input("请输入商品数量："))
sum=float(price*number)

print("商品名称：",name)
print("商品单价：%.2f" % price,"元")
print("商品数量：",number)
print("商品总价：%.2f"% sum,"元")