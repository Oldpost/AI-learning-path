# if 条件表达式 ：语句
# 表达式为True 则执行语句
a = 20 
if a > 10 : print('执行条件判断语句') # 执行条件判断语句
# if 只能控制紧跟后面的语句
if a > 30 : print('a > 30') # 
print('我会执行吗') # 我会执行吗
# 想要if控制多条语句，需要编写代码块
# 缩进表示代码块，或者4个空格（推荐   ）
if a > 30 :
    print('a > 10') # a > 10
    print('我是代码块里的，也执行拉') # 我是代码块里的，也执行拉
    # 。。。。
print('我是代码块外的内容，不受if影响了')

num = 28
if num > 10 or num < 20 :
    print('num比10大，或比20小') # num比10大，或比20小


# input()函数 获取用户的输入，返回字符串类型
# 可用于暂时阻止程序结束
val = int(input('输入你的年龄：'))
print('你的年龄：',val)

# if 条件表达式 else
if val > 17 :
    print('成年了')
    print('代码块...')
else :
    print('还未成年')

# if 条件表达式1 elif 条件表达式2 else
if val > 30 :
    print('快老了')
elif val > 17:
    print('刚满18岁~')
else :
    print('还未成年')

# 循环语句 while 和 for 
# i = 0 
# while i < 10 :
#     print(i)
#     i+=1
# else :
#     print('while结束')
# 获取1000以内的水仙花数
i = 100
while i < 1000:
    # 百位数
    b = i // 100
    s = i % 100 // 10
    g = i % 10
    # print(i,'=',b,s,g)
    if b ** 3 + s ** 3 + g ** 3 == i :
        print('水仙数：',i)
    i += 1

# 输入的值是否是质数（只能被1个自身整除）
y = 2
flag = True
while y < val and flag:
    if val % y == 0 : flag = False
    y += 1   
if flag : 
    print(val,'是质数')
else :
    print(val,'不是质数')

# break 立即退出循环语句，包括else
i = 0
while i < 5:
    if i == 3 :
        break
    print(i)
    i += 1
else : print('循环结束') # 不会打印

# continue 跳过本次循环
i = 0
while i < 5:
    i += 1
    if i == 3 :
        continue
    print(i)
else : print('循环结束') # 循环结束

# pass 用来占位，无其他意义
print('=============')
i = 0
if i < 5 : pass

# 通过模块对Python进行扩展
# 引入time模块,通缉运行时间
from time import *
begin = time()

# 求1-100000 以内的质数
i = 2
while i < 100000 :
    j = 2
    flag = True
    while j < i and j < 7 and flag :
        if i % j == 0 :  flag = False
        j += 1
    if flag : print(i)
    i += 1
end = time()
print('求质数花费了：', end - begin,'秒')