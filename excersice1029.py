#Eg1

number = int(input ("请输入学号："))
love = int(input("请输入最喜欢的数字："))
xinyuan = input("请输入最近的心愿：")
print (f"学号{number}的同学最喜欢的数字是{love},最近的心愿是{xinyuan}")

#Eg2

keys = ["学号","姓名","输出","经济","扛伤"]

new_dict1 = dict.fromkeys(keys)   #字典1
new_dict1["学号"] = "555"
new_dict1["姓名"] = "牛马1"
new_dict1["输出"] = 2
new_dict1["经济"] = 22
new_dict1["扛伤"] = 0.2

new_dict2 = dict.fromkeys(keys)   #字典2
new_dict2["学号"] = "666"
new_dict2["姓名"] = "牛马2"
new_dict2["输出"] = 1
new_dict2["经济"] = 11
new_dict2["扛伤"] = 0.1

s1 = []
s1.append(new_dict1)
s1.append(new_dict2)
print(s1)

#Eg3

f = open("test1.txt","w")  #目前来看，默认保存位置与运行文件相同，"w"是追加写，"a"是覆盖写
print(*s1,file = f,sep="\n")
f.close()

#Notes：
#python的范围默认是左闭右开的，如
#for i in range(10)
#10 = [0,10)
#for在python仍然是遍历i次
#while仍然是有限条件内的循环
