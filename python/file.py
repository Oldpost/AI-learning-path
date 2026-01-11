# 文件（File）
# 通过python 对计算机中的文件进行增删改查的操作

# 创建文件

# open(file, mode='r', buffering=-1, encoding_=None, errors=None, newline=None, closefd=True, opener=None)
# 打开文件，并返回一个对象（打开的文件）
# open()打开文件，可以将文件分为两种类型
#   - 纯文本，utf-8等编码编写的文本文件(默认，且默认的编码为None)
#   - 二进制文件，图片、mp3、ppt等
# 参数：
#   - file文件名 必填

# 目标文件和当前文件在同一目录，则直接写文件名
# fileName = 'demo.txt'
# fileObj = open(fileName) 
# print(fileObj) # <_io.TextIOWrapper name='demo.txt' mode='r' encoding='cp936'>

# 目标文件和当前文件不在同一目录，则写文件路径
# 在windows 系统使用时，可以用/ 来代替\，或者使用 \\ 来代替
fileName = 'static/demo.txt'
fileObj = open(fileName,encoding='utf-8') 
print(fileObj) # <_io.TextIOWrapper name='static/demo.txt' mode='r' encoding='cp936'>

# 如果目标文件和当前文件不在同一级，可以使用..返回上一级

# 如果文件相隔比较远，可以用绝对路径
# fileName = r'C:\Users\Administrator.DESKTOP-CN54R36\Desktop\test.txt'
# fileName = 'C:/Users/Administrator.DESKTOP-CN54R36/Desktop/test.txt'


# 找不到文件会报错
# Traceback (most recent call last):
#   File "E:\course\python\file.py", line 11, in <module>
#     open(fileName)
#     ~~~~^^^^^^^^^^
# FileNotFoundError: [Errno 2] No such file or directory: 'demo1234.txt'

# read(size=-1)读取文件，默认全部读取
content = fileObj.read(6)
print(content)
print(len(content)) # 6
# 当文件比较大，会一次性将文件的内容加载到内存中，导致内存泄漏
# 所以对较大的文件，不要直接调用read()
# read()中的参数size,指定要读取的字符的数量，默认-1，表示全部
# 如果连续调用read() 都是从上一次read()的位置往下读取，直到读取完，返回'' 空串


# 关闭文件
fileObj.close() # 不推荐

# with ... as 语句 推荐
with open(fileName,encoding='utf-8') as fileObj:
    # 在with语句中，可以直接使用fileObj来做文件操作
    # 此时这个文件只能在with中使用，一旦with结束则文件自动关闭
    pass

# 异常处理
try: 
    with open(fileName,encoding='utf-8') as fileObj:
        print(fileObj.read())
except FileNotFoundError:
    print('文件不存在')


# 读取大文件的方式
try: 
    with open(fileName,encoding='utf-8') as fileObj:
        print('-'*20)
        # 定义一个变量，指定每次读取的大小
        chunk = 10
        content = 1
        # 循环读取文件内容
        while True :
            content = fileObj.read(chunk)
            if not content:
                break
            print(content,end='')
        print('')
        print('-'*20)
except FileNotFoundError:
    print('文件不存在')

# --------------------
# I'm Silvia
# 我是中文，可能会出现乱码
# --------------------

# readline() 按行读取
# 读取一行内容
# readlines() 按行读取
# 一次性读取到的内容封装到一个列表中返回
# r = fileObj.readlines()
# print(r)

# write()文件写入
# open()打开的文件必须指定打开文件所要做的操作：读、写、追加（默认是读取，读取时不可修改文件内容）
# r: 只读
# w：可写（文件不存在则创建文件，文件存在则覆盖原来文件中的所有内容）
# a：追加内容（文件不存在则创建文件，文件存在则项文件中追加内容）
# x：新建文件，文件不存在则创建文件，文件存在则报错
# t：读取文本文件（相当于rt）
# b：读取二进制文件

# 读取文本文件时，size 是以字符为单位
# 读取二进制文件时，size 是以字节为单位

# + 为操作符增加功能
# r+ ：即可读又可写，但是文件不存在会报错
# w+ ：
# a+ ：

try: 
    with open('static/demo2.txt',mode='a',encoding='utf-8',) as fileObj:
        # 首次写入会覆盖原来的内容 
        fileObj.write('我是新内容123')
        # 多次写入时追加
        fileObj.write('我是新内容456')
        # 写入非字符串时需要转换
        fileObj.write(str(123))
        # 换行需要加上\n
        fileObj.write('我是新内容789\n')
       
        fileObj.write('我是新的一行')

except FileNotFoundError:
    print('文件不存在')

# tell()当前读取文件的位置
# seek(index[,计算方式]) 修改当前读取文件的位置
# index：负数表示减去，表示的是字节。当读取的是文本文件时，需要注意字符占多少个字节
# 计算方式：0：默认值，从头计算   1：从当前位置计算 2：从最后位置开始计算


# 文件的其他操作
import os
import pprint
r = os.listdir('.') # 获取指定目录(默认为.)的目录结构
pprint.pprint(r)

# 获取当前所在的目录
g = os.getcwd()
print(g) # E:\course\python

# 切换当前所在的目录
# os.chdir('C:/')
# g = os.getcwd()
# print(g) # C:\

# 在当前目录下创建目录
os.mkdir('aaa') # 目录存在会报错 FileExistsError

# 删除目录
os.rmdir('aaa') # 目录不存在会报错FileNotFoundError

# open('static/demo2.txt','w')
# 删除文件
# os.remove('static/demo2.txt')

# 重命名和移动文件目录
# os.rename('static/demo2.txt','demoNew2.txt') # 文件存在报错FileExistsError