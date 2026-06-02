count=1
number=18
guess=int(input("请猜测一个数字(1~100):"))
while guess!=number:
    if guess>number:
        guess=int(input("该数字大了，再猜一次："))
        count+=1
    else:
        guess=int(input("该数字小了，再猜一次："))
        count+=1

print("猜中了！总共猜了",count,"次")        