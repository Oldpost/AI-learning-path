# %f 表示浮点数占位符，2.3 表示最小2位，最大3位
a= 'hello%3.5f'%(123.456789)
# %s 表示字符串占位符，2.3 表示最小2位，最大3位
b= '我是%2.4s'%('HUMEI')
# %d 表示浮点数占位符,保留整数部分
C= 'hello %3.4d'%(-123456.789)
# 在字符串前使用F创建一个格式化字符相当于js的``
d=f'hi {a} {b}'
# boolean 值为首字母大写
f=True
# None 为空值
g=None
print(g)
# 检查类型
h=type(a)
print(h)
# 对象就是内存里面的一个存储空间
# 每个对象都要保存3种数据:
# id: 标识 可通过id() 查询对象id 对象一经创建id就不会改变
# type：类型 type()查询对象类型 int str float bool ... ，对象一经创建type就不会改变（Python是一门强类型语言）
# a = 123 会报错 IndentationError: unexpected indent，因为前面已经给a赋值 是str类型
# value：值 分可变对象和不可变对象

# 变量：内存有专门存储变量名的区域 存储变量名和对象id
# eg: a = 123 变量名a, 对象id为 123 的id
# 变量重新赋值的时候会改变对象id
# eg: a = 456 这时候变量a中存储的对象id就会变成456的id
# 变量和变量之间相互独立，修改一个变量不会影响另一个变量。

i = 123
j = i
i = 456
print(i,j) # 456 123

# 类型转换不会改变对象本身的类型，而是根据当前对象的值创建一个新的对象
# 类型转换的4种函数int() float() str() bool()
# print(bool(a)) # True
# 如果要改变原来的变量，则需要对变量进行重新赋值
a = 123

test = 'hi'
test = 123
print(type(test))
print(test - True)
# / 除法 // 整除，只保留整数位 ** 幂运算，求一个值的几次幂  % 求余数
print(2 ** 4) # 16
print(16 ** 0.5) # 平方根 4.0

# 关系运算符 is is not 比较的是对象的id
print(1 is True) # False
print(1 is not True) # True

# == 和 != 比较的是两个对象的值

# 逻辑运算符
# not: 逻辑非 一元运算符
a = True
print(not a) # False
# and: 逻辑与
a = True and False
print(a) # False
True and print('and 会打印出来')
False and print('and 不会打印出来')

# or: 逻辑或
a = 0 or 1
b = False or True
print(a,b) # 1 True
True or print('or 不会打印出来')
False or print('or 会打印出来')

# 非布尔值的与或运算 Python 会将其当做布尔值运算，并且返回原值
# 与：如果第一个值为False,则直接返回第一个值，否则返回第二个值
print(1 and 2) # 2
print(1 and 0) # 0
print(0 and 1) # 0
print(0 and None) # 0
# 或：如果第一个值为True,则直接返回第一个值，否则返回第二个值
print(1 or 2) # 1
print(1 or 0) # 1
print(0 or 1) # 1
print(0 or None) # None

# 条件运算符 三元运算符
# 语句1 if 条件表达式 else 语句2
# 条件表达式 为True 执行语句1 否则执行语句2 并返回执行结果
a = 40
b = 50
c = 30
print('执行语句1') if a > b else print('执行语句2') # 执行语句2
# 求最大值
max = a if a > b else b
print(max) # 20  n
# 运算符的优先级
max = a if a > b and a > c else b if b > c else c  # 不推荐
print(max) # 50
# 执行顺序：a if ( a > b and a > c ) else b ( if b > c  else c )

print(1 or 2 and 3) # 1

print(10 < 20 > 15) # True


 