# 函数
# 函数也是一个对象

# 创建函数： def 函数名([形参1，形参2...]) : 代码块
def sum(params1=1,params2=2,params3=3) :
    print(params1+params2+params3)
    print('params1=',params1)
    print('params2=',params2)
    print('params3=',params3)

print(sum) # <function fn at 0x000001BADD73F880>
print(type(sum)) # <class 'function'>

# 调用函数 函数名([形参1，形参2...])
sum(2,3) # 参数1 参数2

# 关键字参数
sum(params3 = 5)

# 位置参数和关键字参数可以混合使用,位置参数必须在前面, 位置参数和关键字参数 不可重复
sum(2,params3 = 5)
# sum(params3 = 5,2) # SyntaxError: positional argument follows keyword argument
# sum(2,params1 = 3) # TypeError: sum() got multiple values for argument 'params1'

# 函数在调用时不会检查实参的类型，实参可以传递任意类型的对象

# 在函数中对形参重新赋值，不会影响其他的变量
def fn(a) :
    a = a+10
    print('a=',a) # a= 20

b = 10
fn(b)
print('b=',b) # a= 10

# 当形参是一个可变对象，改变形参的值，会影响所有指向该对象的变量
def fn2(a) :
    a[0] = a[0]+10
    print('a=',a) # a= [11, 2, 3]
c = [1,2,3]
fn2(c)
print('c=',c) # c= [11, 2, 3]

# 不定长参数：在形参前加上*，可获取所有的实参
# 跟元组的解包一样，所有的实参保持到一个元组中
# 注意：
# 1.只能有一个形参带星号
# 2.带星号的参数可以是任意位置，但是星号形参后面的所有形参，必须以关键字参数的形式传递
def sum2(params1=1,*params,paramsN = 2) :
    res = params1 + paramsN
    # 遍历元组
    for n in params:
        res += n
    print(res,params,type(params))

sum2() # 3 () <class 'tuple'>
sum2(1,2,3,4,paramsN = 5) # 15 (2, 3, 4) <class 'tuple'>

# 如果在形参的开头直接写一个*,则要求所有的参数必须以关键字的形式传递
def sum3(*,a,b,c) :
    print(a,b,c)

sum3(a=10,c=20,b=30) # 10 30 20

# *形参只能接收位置参数
def fn3(*params) :
    print(params)
# fn3(b=1) #fn3() got an unexpected keyword argument 'b'

# **形参可以接收其他关键字参数，他会将这些参数统一保存到一个字典中
# **形参只能有一个，并且必须写在所有参数的最后
def fn4(params1,params2,**params) :
    print(params1,params2,params,type(params))
fn4(params1=1,params2=2,c=4) # 1 2 {'c': 4} <class 'dict'>


# 参数的解包
# 传递实参时，可以在序列类型的参数前添加星号，这样会自动将序列中的元素依次作为参数进行传递
# 序列的元素的个数必须和形参的个数一样
def fn4(a,b,c) :
    print(a,b,c)
t = (10,20,30)
fn4(*t) # 10 20 30

# 字典可以通过 ** 解包
# 字典中的key必须和函数的形参一致
# d = {'a':100,'b':200,'c':300,'d':400}  fn4() got an unexpected keyword argument 'd' 
d = {'a':100,'b':200,'c':300}
fn4(**d) # 100 200 300

# 函数返回值 return
def sum4(*nums) :
    res = 0
    for n in nums :
        res += n
    return res

print(sum4(1,2,3,4,5)) # 15

# 如果只写了一个return 或者不写，相当于 return None

# return 一旦执行，函数后面的代码不会再执行

# 形参可以通过 : 描述参数类型。只有描述作用，不会强制类型
def fn5(a:int,b:bool,c:str = 'hello') :
    print(a,type(a))
    print(b,type(b))
    print(c,type(c))

# 求任意数的阶乘
def factorail(n:int) :
    '''
    求任意数的阶乘
    '''
    mul = n
    for i in range(1,n) :
        print(i+1)
        mul *=  i
    return mul
print(factorail(10)) # 3628800
help(factorail)

# 递归
# 递归式函数：在函数中引用自己
def factorail2(n) : 
    '''
    求任意数的阶乘
    '''
    if n == 1 :
        # 1的阶乘就是1，直接返回
        return 1
    return n * factorail2(n-1)

print(factorail2(10)) # 3628800

# 递归练习1
# 求任意数字做幂运算 n** i
def power(n:int,i:int) :
    '''
    求任意数字做幂运算 n** i
    '''
    if i == 1:
        return n
    return n * power(n,i-1)
print(power(8,6)) # 262144
print(8 ** 6) # 262144

# 递归练习2
# 检查字符串是否是回文字符串：字符串从前往后和从后往前一样 eg:abcba
def palindrome(s):
    '''
    检查字符串s是否是回文字符串
    '''
    if len(s) < 2 :
        return True
    elif s[0] != s[-1] :
        return False
    return palindrome(s[1:-1])

print(palindrome('asdfghgfdsa')) # True
print(palindrome('asdfghgfdha')) # False

# 高阶函数
# 接收一个或多个函数作为参数，或者将函数作为返回值返回
def fn6(n):
    '''
    判断n是否为偶数
    '''
    if n % 2 == 0 :
        return True
    return False

def fn7(n):
    '''
    判断n是否大于5
    '''
    if n >  5 :
        return True
    return False

lst = [1,2,3,4,5,6,7,8,9,10]
def fn8(ls,fn):
    '''
    高阶函数示例
    根据形参fn 返回新列表
    '''
    newList = []
    for n in ls:
        if fn(n): newList.append(n)
    return newList
print(fn8(lst,fn6)) # [2, 4, 6, 8, 10]
print(fn8(lst,fn7)) # [6, 7, 8, 9, 10]

# filter(函数,需要过滤的序列) 从序列中过滤出符合条件的元素，保存到一个新的序列中
# 返回值：过滤后的新序列(可迭代的结构)
print(filter(fn6,lst),list(filter(fn6,lst))) # <filter object at 0x000001A992072CE0> [2, 4, 6, 8, 10]

# 匿名函数 lambda 
# 语法：lambda 参数列表 ： 返回值
def fn9(a,b): return a + b
fn10 = lambda a,b : a + b # 不推荐

r = filter(lambda n: n % 3 == 0,lst)
print(list(r)) # [3, 6, 9]

# map() 对可迭代对象中的所有元素做指定的操作，然后将其添加到一个新的对象中返回
r = map(lambda i : i + 1,lst)
print(list(r)) # [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# sort() 对列表中的元素进行排序，默认比 unicode 编码 大小（升序）
l = ['bb','sss','dssss','sffa']
l.sort()
print(l) # ['bb', 'dssss', 'sffa', 'sss']
# 传参key 
l.sort(key = len) #  根据长度比较
print(l) # ['bb', 'sss', 'sffa', 'dssss']
l = [2,5,'1',3,'6','4']
l.sort(key = int) # 全部转换为整数比较
print(l)  # ['1', 2, 3, '4', 5, '6']
l.sort(key = str) # 全部转换为字符串比较
print(l)  # ['1', 2, 3, '4', 5, '6']

# sorted() 和sort用法基本一致，但是sorted可以对任意序列进行排序
# sorted() 不会影响原来的对象，而是返回一个新的对象
l = [2,5,'1',3,'6','4']
newL = sorted(l,key = int)
print(l,newL) # [2, 5, '1', 3, '6', '4'] ['1', 2, 3, '4', 5, '6']
l = '1864187648731'
newL = sorted(l,key = int)
print(l,newL) # 1864187648731 ['1', '1', '1', '3', '4', '4', '6', '6', '7', '7', '8', '8', '8']


# 闭包：将函数作为返回值返回

def fn11():
    a = 10
    def inner(): 
        print('fn11函数内定义的变量a:',a)
    return inner

f = fn11()
f() # fn11函数内定义的变量a: 10

# f 是一个函数，是调用fn11()后返回的函数
# f 属于fn11 函数内的变量，不是全局变量
# f 能够访问到fn11 函数内的变量

# 通过闭包可以创建只有当前函数能访问的变量
# 将私有数据隐藏到闭包中
def sum5(l):
    '''
    求列表的和
    '''
    sum = 0
    for n in l:
        sum += n
    return sum
# 闭包
def makeAverager():
    '''
    求列表的平均值
    '''
    nums = []
    def averager(n):
        nums.append(n)
        return sum5(nums) / len(nums)
    return averager

ave = makeAverager()
print(ave(10)) # 10.0
print(ave(20)) # 15.0
print(ave(30)) # 20.0

# 形成闭包的条件：
# 1.函数嵌套
# 2.将内部函数作为返回值返回
# 3.内部函数必须要使用到外部函数的变量，eg:averager 使用到 makeAverager 的 nums


# 装饰器
# 根据现有的函数创建一个新的函数,在不修改原来的函数情况下扩展任意的函数
def add(a,b,c):
    return a+b+c

def mul(a,b):
    return a*b

def beginEnd(fn):
    '''
    创建一个函数，对原函数进行扩展
    '''
    def newFun(*args,**kwargs):
        print('函数执行开始~')
        # print(args,*args) # (10, 33) 10 33
        # print(kwargs,**kwargs) # {}

        r = fn(*args,**kwargs)
        print('函数执行完毕~')
        return r 
    return newFun

def newBeginEnd(fn):
    '''
    创建一个函数，对原函数进行扩展
    '''
    def newFun(*args,**kwargs):
        print('newBeginEnd执行开始~')
        # print(args,*args) # (10, 33) 10 33
        # print(kwargs,**kwargs) # {}

        r = fn(*args,**kwargs)
        print('newBeginEnd执行完毕~')
        return r 
    return newFun

r = beginEnd(add)
print(r(123,456,789)) # 1368
r = beginEnd(mul)
print(r(10,33)) # 330

print('=' * 60)

# 在定义函数时，可以通过@装饰器，来使用指定的装饰器，来装饰当前的函数
# @指定多个装饰器，先函数将会按照从内向外的方式装饰
@newBeginEnd
@beginEnd
def sayHello():
    print('大家好~~')

sayHello()
# newBeginEnd执行开始~
# 函数执行开始~
# 大家好~~
# 函数执行完毕~
# newBeginEnd执行完毕~