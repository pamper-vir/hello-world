import random
i=1
pwin=0
cwin=0
while True:
    player=input("你要出什么呢？")
    computer=random.randint(1,3)
    if computer==1:
        print("电脑出了石头")
    elif computer==2:
        print("电脑出了剪刀")
    elif computer==3:
        print("电脑出了布")

    if player=="石头" and computer==2:
        print("你赢了第",i,"局")
        i+=1
        pwin+=1
    elif player=="石头" and computer==3:
        print("你输了第",i,"局")
        i+=1
        cwin+=1
    elif player=="石头" and computer==1:
        print("第",i,"局平局")
        i+=1

    if player=="布" and computer==1:
        print("你赢了第",i,"局")
        i+=1
        pwin+=1
    elif player=="布" and computer==2:
        print("你输了第",i,"局")
        i+=1
        cwin+=1
    elif player=="布" and computer==3:
        print("第",i,"局平局")
        i+=1

    if player=="剪刀" and computer==3:
        print("你赢了第",i,"局")
        i+=1
        pwin+=1
    elif player=="剪刀" and computer==1:
        print("你输了第",i,"局")
        i+=1
        cwin+=1
    elif player=="剪刀" and computer==2:
        print("第",i,"局平局")
        i+=1

    if cwin==3 or pwin==3:
        break
if pwin==3:
    print("恭喜你赢了")
else:
    print("你输咯")