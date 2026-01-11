# 序列
# 数据结构：计算机中数据存储的方式
# 序列：最基本的一种数据结构 
# 序列的分类：
#   -可变序列：列表
#   -不可变序列：字符串(str)、元组(tuple)
# 以下的操作为序列的通用操作

# 创建空列表
myList =  [1,2,3,4,5,6,7,8,9,10]
print(myList,myList[1])
# 不可以获取列表中没有的元素
# print(myList[10]) IndexError: list index out of range

# len() 获取列表的长度
print(len(myList)) # 10

# 切片: 列表[起始位置(可选):结束位置(可选)] 包括起始位置，不包括结束位置。返回新列表，不改变原列表
newList = myList[3:]
print(myList,newList) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] [4, 5, 6, 7, 8, 9, 10]
print(myList[:3]) # [1, 2, 3]
print(myList[:]) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 列表[起始位置(可选):结束位置(可选):步长] 步长表示每次获取元素的间隔，默认为1，不能为0，可以为负数
print(myList[0:5:2]) # [1, 3, 5]
print(myList[0:5:-2]) # []
print(myList[::-2]) # [10, 8, 6, 4, 2]
print(myList[9:1:-2]) # [10, 8, 6, 4]

# + 和 * 
# + 将列表拼接为一个列表
testList = [1,2,3] + [4,5,6]
print(testList) # [1, 2, 3, 4, 5, 6]
# * 将列表重复指定的次数
print([1,2,3] * 5) # [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]

# in 和 not in
# 检查指定元素是否在列表中
stus = [1,2,3,4,5,6,7,8,9,10]
print( 1 in stus) # True
print( 1 not in stus) # False

# min() 和 max()
arr = [10,1,2,3,100,77,2,3,4,5,2]
print(min(arr)) # 1
print(max(arr)) # 100

# 两个方法(method) 
# list.index(value[,start[,stop]]) 获取指定元素在列表中第一次出现的索引，如果没有，则报错
# start: 表示从什么位置开始查找,end 表示结束位置(不包括) 都是可选
print(arr.index(2)) # 2
print(arr.index(2,3)) # 6
# print(arr.index(2,3,6)) # ValueError: 2 is not in list
print(arr.index(2,3,7)) # 6

# list.count(value) 统计元素在列表中的次数 
print(arr.count(2)) # 3

# ===================只适用于数组=====================
# 数组的修改
print(stus) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
stus[0] = 100
print(stus) # [100, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 删除
del stus[2]
print(stus) # [100, 2, 4, 5, 6, 7, 8, 9, 10]

# 切片修改
stus[0:2] = 'sdf'
print(stus) # ['s', 'd', 'f', 4, 5, 6, 7, 8, 9, 10]
# stus[0:2] = 123
# print(stus) # TypeError: must assign iterable to extended slice 切片赋值必须传递序列
stus[0:3] = [12,13,14,15]
print(stus) # [12, 13, 14, 15, 4, 5, 6, 7, 8, 9, 10]
stus[0:0] = ['嘿嘿']
print(stus) # ['嘿嘿', 12, 13, 14, 15, 4, 5, 6, 7, 8, 9, 10] 相当于插入
# 当设置了步长，序列中的元素个数必须与切片中元素的个数一致
stus[::2] = [1,2,3,4,5,6]
print(stus) # [1, 12, 2, 14, 3, 4, 4, 6, 5, 8, 6, 10]

# 通过切片删除
del stus[0:2]
print(stus) # [2, 14, 3, 4, 4, 6, 5, 8, 6, 10]
stus[0:2] = []
print(stus) # [3, 4, 4, 6, 5, 8, 6, 10]

# ==============================================

# list() 将其他序列转换为数组
a = 'hello'
print(list(a)) # ['h', 'e', 'l', 'l', 'o']

# 列表的方法
student = ['孙悟空','猪八戒','沙和尚']
print('原列表',student) # 原列表 ['孙悟空', '猪八戒', '沙和尚']

# append() 添加元素
student.append('唐僧')
print(student)  # ['孙悟空', '猪八戒', '沙和尚', '唐僧']

# insert(index,value) 插入元素 等价于 sequence[index:index] = [value]
student.insert(2,'白龙马1')
print(student)  # ['孙悟空', '猪八戒', '白龙马1', '沙和尚', '唐僧']
student[2:2] = ['白龙马2']
print(student)  # ['孙悟空', '猪八戒', '白龙马2', '白龙马1', '沙和尚', '唐僧']

# extend(iterable) 使用iterable（序列）的内容扩展列表 等价于seq[len(seq):len(seq)] = iterable
student.extend(['白骨精','观音菩萨'])
print(student) # ['孙悟空', '猪八戒', '白龙马2', '白龙马1', '沙和尚', '唐僧', '白骨精', '观音菩萨']

# pop(index) 删除 index位置的元素并返回,不传则删除最后一个元素
val =  student.pop(3)
print(val,student) # 白龙马1 ['孙悟空', '猪八戒', '白龙马2', '沙和尚', '唐僧', '白骨精', '观音菩萨']

# remove(value) 删除第一个指定的元素 
student.remove('白骨精')
print(student) # ['孙悟空', '猪八戒', '白龙马2', '沙和尚', '唐僧', '观音菩萨']

# reverse() 反转列表
student.reverse()
print(student) # ['观音菩萨', '唐僧', '沙和尚', '白龙马2', '猪八戒', '孙悟空']

# sort() 对列表进行排序，默认升序排序
myList = list('asfdjakshfgka')
print(myList) # ['a', 's', 'f', 'd', 'j', 'a', 'k', 's', 'h', 'f', 'g', 'k', 'a']
myList.sort() # ['a', 'a', 'a', 'd', 'f', 'f', 'g', 'h', 'j', 'k', 'k', 's', 's']
print(myList)
# 降序排列
myList.sort(reverse = True)
print(myList) # ['s', 's', 'k', 'k', 'j', 'h', 'g', 'f', 'f', 'd', 'a', 'a', 'a']

# clear() 清空
student.clear()
print(student) # []

# 遍历列表
# while 循环 不推荐
len = len(myList)
i = 0
while i < len :
    print(myList[i])
    i += 1

# for 循环 推荐
# 语法 for 变量 in 序列 ：代码块
for s in myList :
    print(s) # s 为序列中的值

# range() 是一个函数，生成一个自然数的序列
# 三个参数：
# 起始位置：可省略，默认为0
# 结束位置
# 步长：可省略，可为负数，默认为1
# 主要用来配合for循环
r = range(5)
print(list(r)) # [0, 1, 2, 3, 4]
r = range(1,5,2) 
print(list(r)) # [1, 3]
r = range(10,0,-1)
print(list(r)) # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

for i in range(10) :
    print(i) # 0-9

# EMS 练习
# 可查询/添加/删除/退出

# 元组 tuple
# 不可变的序列，操作方式基本和列表一致

# () 创建一个tuple
myTuple = () # 创建一个空元组
print(myTuple) # ()
myTuple = (1,2,3,4,5) 
print(myTuple) # (1, 2, 3, 4, 5)
print(myTuple[3]) # 4

# 当元组不是空元组时，括号可以省略,并且至少有一个逗号 ','
myTuple = 10,20,30
print(myTuple) # (10, 20, 30)
myTuple = 10,
print(myTuple) # (10,)

# 元组的解包（解构）（适用于所有的序列）
myTuple = 10,20,30,40
a,b,c,d = myTuple
print(a,b,c,d) # 10 20 30 40

# 当需要交换两个变量的值，就可以利用元组的解构
a = 100
b = 300
print(a,b) # 100 300
a , b = b , a
print(a,b) # 300 100

# 元组解包时，变量的数量必须与元组中元素的数量一致
# 或者可以在变量前添加 星号 '*'，不能同时出现2个及以上的星号

myTuple = 10,20,30,40,50
a, b, *c = myTuple
print(a,b,c) # 10 20 [30, 40, 50]
a, *b, c = myTuple
print(a,b,c) # 10 [20, 30, 40] 50
*a, b, c = myTuple
print(a,b,c) # [10, 20, 30] 40 50

# 可变对象 值对象的值可变,id 不会变
# 可变对象: 列表、
