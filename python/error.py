# 异常和文件

# 程序出现异常程序会立即停止 
# 处理异常
# else 可以不写，except 和 finally 必须写一个
print('-'* 40)
try:
    # 可能出错的代码
    print(10/1)
except:
    # 放置出错后的处理方式
    print('出错了') # 出错了
else: 
    # 代码正常执行的
    print('没有错，继续执行')
finally:
    # 该代码块总会执行，放置必须执行的代码
    pass
print('-'* 40)

# 异常的传播: 全局和函数
# 当在函数中出现异常时，如果在函数中对异常进行了处理，则异常不会再向上传播，直到传递到全局作用域。未处理则抛出异常并终止程序

# def fn():
#     print(10/0)
#     print('hello,fn')
# fn()
# 未处理异常，异常传播到fn() 方法调用处
# Traceback (most recent call last):
#   File "E:\course\python\errorAndFile.py", line 23, in <module>
#     fn()
#     ~~^^
#   File "E:\course\python\errorAndFile.py", line 20, in fn
#     print(10/0)
#           ~~^~
# ZeroDivisionError: division by zero

def fn2():
    print(10/0)
    print('hello,fn')

try:
    fn2()
except:
    # 处理异常，不会再报错
    pass

# 出现异常时，所有异常都会封装到一个异常对象里
try:
    print(name)
    print(10/0)
except NameError:
    # 如果except后跟着一个异常类型，则它只会捕获该类型的异常
    print('出现NameError异常') # 出现NameError异常
except ZeroDivisionError:
    print('出现ZeroDivisionError异常') # 不会触发
except Exception as e:
    # Exception 是所有异类的父类，如果except 后面跟着Exception,也会捕获到所有异常
    print('捕获所有异常',e,type(e)) # 不会触发
except:
    # 如果except后不跟任何内容，则它会捕获到所有的异常
    # 必须放在最后，否则会报错 SyntaxError: default 'except:' must be last
    print('捕获所有异常') # 不会触发

# 获取异常对象
try:
    print(name)
except Exception as e: # except 异常名 as 异常对象
    print('捕获所有异常',e,type(e)) # 捕获所有异常 name 'name' is not defined <class 'NameError'>

# raise 抛出异常
def add(a,b):
    if a < 0 or b < 0:
        # raise 抛出异常
        # raise Exception
        # 告诉异常的信息
        raise Exception('两个参数中不能有负数')
    r = a + b
    return r

# add(-10,20)
# Traceback (most recent call last):
#   File "E:\course\python\errorAndFile.py", line 79, in <module>
#     add(-10,20)
#     ~~~^^^^^^^^
#   File "E:\course\python\errorAndFile.py", line 75, in add
#     raise Exception('两个参数中不能有负数')
# Exception: 两个参数中不能有负数

# 自定义异常类，只需要继承一个类：Exception
class myError(Exception):
    pass

def add2(a,b):
    if a < 0 or b < 0:
        # raise 抛出异常
        # raise Exception
        # 告诉异常的信息
        raise myError('自定义的异常')
    r = a + b
    return r

add2(-10,20)
# Traceback (most recent call last):
#   File "E:\course\python\errorAndFile.py", line 103, in <module>
#     add2(-10,20)
#     ~~~~^^^^^^^^
#   File "E:\course\python\errorAndFile.py", line 99, in add2
#     raise myError('自定义的异常')
# myError: 自定义的异常