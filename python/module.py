# 模块化(module)
# 方便开发、方便维护、方便复用
# 模块名要符合标识符的规范 下划线或者驼峰

# 引入模块
#   1.import 模块名
#   2.import 模块名 as 模块别名
#       - 可以引入一个模块多次，但是模块的实例只会创建一个
#       - 可以在任意位置调用，但是一般统一写在文件开头
#       - 每一个模块内部都有一个__name__属性，通过这个属性可以获取模块的名字
#       - __name__ 属性为 __main__的模块是主模块，一个程序中只会有一个主模块

# import testModule
# print(testModule) # <module 'testModule' from 'E:\\course\\python\\testModule.py'>

import testModule as test
import package # 引入的是package 文件夹里的 __init__.py 文件
from package import c # 引入的是package 文件夹里的 c.py 文件

print(test) # <module 'testModule' from 'E:\\course\\python\\testModule.py'>
print(__name__) # __main__
print(package.a) # 123
print(package.b) # 456
print(c.p) # 789

package.test() # test触发了


# 包 package
# 包也是一个模块，当模块需要分解为多个模块时，这时就需要包
# 普通模块是一个文件，包是一个文件夹
# 包中必须要有一个 __init__.py的文件

# __pycache__ 是模块的缓存文件
# py代码在执行前，需要被解析器先转换为机器码，再执行
#   为提高程序运行的性能，python在编译过一次之后，将代码保存到一个缓存文件中，避免重复编译

# python的标准库
# 随python的安装自动安装

# sys模块(系统) 提供一些变量和函数，使我们可以获得python解析器的信息
# 或者通过函数来操作python
# 引入
import os
import sys 
import pprint 

# sys.argv：获取执行代码时，命令行所包含的参数，并返回一个数组
# eg： 命令行执行 python .\module.py aa dd ff
print(sys.argv) # ['.\\module.py', 'aa', 'dd', 'ff'] 

# sys.modules ：获取当前程序中引入的所有模块，并返回一个字典
# eg： 命令行执行 python .\module.py aa dd ff
# print(sys.modules) # key是模块名，value是模块对象

# pprint 模块提供了一个pprint()方法，对打印的对象做简单的格式化
pprint.pprint(sys.modules)

# sys.path ：返回列表，保持的是模块的搜索路径
print(sys.path)

# sys.platform ： 表示当前python运行的平台
print(sys.platform) # win32

# sys.exit() ： 函数用来退出程序
# print(sys.exit('程序出现异常结束')) # 程序出现异常结束 被打印
# print('aaaaa')  # 不会被执行

# os 模块让我们可以对操作系统进行访问
print(os) # <module 'os' (frozen)>

# os.environ : 通过该属性可获取到系统的环境变量
print(type(os.environ)) # <class 'os._Environ'>
pprint.pprint(os.environ['path'])

# os.system : 用来执行操作系统的命令
os.system('dir')