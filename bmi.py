height=float(input("请输入身高(m):"))
weight=float(input("请输入体重(kg):"))
bmi=float(weight/(height*height))
if bmi<18.5:
    print("BMI为:偏瘦")
elif 18.5<=bmi<=23.9:
    print("BMI为:正常")
elif 24.0<=bmi<=27.9:
    print("BMI为:偏胖")
else:
    print("BMI为:肥胖")