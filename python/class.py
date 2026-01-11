# 面向对象(oop)
# Python 是一门面向对象的语言

# 类 class
# 首字母要大写
# 使用class定义类: class 类名([父类])
class MyClass() :
    pass

# 类是type类型的对象
print(id(MyClass),type(MyClass)) # 2126090925328 <class 'type'>

# 创建实例
print(MyClass) # <class '__main__.MyClass'>
mc = MyClass()
print(mc, type(mc)) # <__main__.MyClass object at 0x000001A5D0CF6900> <class '__main__.MyClass'>

# isinstance() 检查一个对象是否是一个类的实例
res = isinstance(mc,MyClass)
print(res)

# 可以向对象中添加变量，对象中的变量成为属性
mc.name = '孙悟空'
print(mc,mc.name) # <__main__.MyClass object at 0x000001A5D0CF6900> 孙悟空

# 类的定义：类和对象都是对现实生活中或者程序中的内容的抽象
# 构成：1.数据(属性)    2.行为(方法)

# 方法调用和函数调用的区别：
# 方法调用时默认传递1个参数
# 这时就需要给sayHello定义一个形参占位

# 在类的代码块中，可以定义变量和函数
#   -变量会成为该类实例的公共属性，所有该类的实例都可以通过 对象.属性名 的形式访问
#   -函数会成为该类实例的公共方法，所有该类的实例都可以通过 对象.方法名() 的形式调用
# 标识人类的类：
class Person:
    # 在类的代码块中，可以定义变量和函数
    # 数据(变量) 共享的 这些不推荐，这里做示例
    # name = '用户'
    # age = 18
    # gender = 1

    # 在类里面定义一些特殊方法：以__开头，以__结束，在实例对象创建之后立即自动调用
    # 不要尝试去调用特殊方法
    def __init__(self,name,age,gender):
        print('我是特殊方法，调用了')
        self.name = name
        self.age = age
        self.gender = gender

    # 函数(方法)
    def sayHello(self,param): 
        # a 是默认传的参数：调用该方法的对象本身（必须定义）
        # b 是实际传进来的参数（可选）
        # 方法中不能直接访问类的属性
        print(f'你好{param}，我是{self.name}，一位{self.gender}性，今年{self.age}岁了')

p1 = Person('孙悟空',1000,'男')
p1.sayHello('老师') # 你好老师，我是孙悟空，一位男性，今年1000岁了
p1.name = '猪八戒'
p1.sayHello('老师') # 你好老师，我是猪八戒，一位男性，今年1000岁了
# del p1.name
# print(p1.name) # 报错



# 类对象和实例对象中都可以保存属性(方法)
#   -如果这个属性(方法)是所有的实力共享的，则应该保存到类对象中
#   -如果这个属性(方法)是某个实例独有的，则应该保存到实例对象中

# 封装：面向对象的三大特征之一
# 封装：隐藏对象中一些不希望被外部访问到的属性或方法
# 如何隐藏：
#   - 将对象中的属性名，修改为一个外部不知道的名字（弱隐藏）
#   - 双下划线开头的属性，是对象的隐藏属性，隐藏属性只能在类的内部访问，不能通过对象访问（假隐藏）
#       - 实际上是将名字修改为了：_类名__属性名，eg: __name -> _Person2__name
#   - 以下划线开头，标识该属性为私有属性，不要随意修改该属性eg：_name（推荐）
# 如何获取和修改对象中的属性：
#   - 提供getter 和 setter 方法使外部可以访问和修改到属性
#   - getter 获取对象中的指定属性(get_属性名)
#   - setter 修改对象中的指定属性(set_属性名)
#   - 可以控制属性是否可读可写
#   - 可以在设置和修改的时候获取数据，比如操作人、操作时间等等，方便管理
class Dog:
    '''
    狗的类
    '''
    def __init__(self,name,age):
        self.hidden_name = name
        self.hidden_age = age


    def sayHello(self):
        print(f'嗨，我是{self.hidden_name}')

    def get_name(self):
        return self.hidden_name

    def set_name(self,name):
        self.hidden_name = name

    def get_age(self):
        return self.hidden_age

    def set_age(self,age):
        if age > 0:
            self.hidden_age = age

# 假隐藏
class Person2:
    '''
    表示人类强隐藏的类
    '''
    def __init__(self,name):
        self.__name = name
    
    def get_name(self):
        return self.__name

    def set_name(self,name):
        self.__name = name

    def sayHello(self):
        print('我是假隐藏的%s'%(self.__name))

p = Person2('猪八戒')
p.__name = '孙悟空'
p.sayHello() # 我是假隐藏的猪八戒,上面的p.__name = '孙悟空' 没有真正改到__name
p._Person2__name = '孙悟空'
p.sayHello() # 我是假隐藏的孙悟空

# getter 方法可以用于一些计算的属性
class Rectangle:
    '''
    表示矩形的类
    '''
    def __init__(self,width,height):
        self.hidden_width = width
        self.hidden_height = height
    
    def get_width(self):
        return hidden_width
    def set_width(self,width):
        self.hidden_width = width

    def get_height(self):
        return hidden_height
    def set_height(self,width):
        self.hidden_height = height

    def get_area(self):
        return self.hidden_width * self.hidden_height

# property 装饰器
# 使用的是属性名，实际上调用的是方法
class Person3:
    '''
    表示装饰器的类
    '''
    def __init__(self,name):
        self._name = name
    
    # property装饰器，用来将一个get方法，转化为对象的属性
    @property
    def name(self):
        return self._name

    # setter方法的装饰器：@属性名.setter
    @name.setter
    def name(self,name):
        self._name = name

p3 = Person3('虎妹')
print(p3.name) # 虎妹
p3.name = '孙悟空'
print(p3.name) # 孙悟空

# 继承: 面向对象的三大特征之一
class Animal:
    '''
    动物
    '''
    def __init__(self,name):
        self._name = name
    def run(self):
        print('%s是动物，它会跑'%(self._name))
    
    def sleep(self):
        print('%s是动物，它会睡觉'%(self._name))

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,name):
        self._name = name

class Cat(Animal):
    '''
    指定父类,直接继承父类的所有属性和方法
    '''
    # 重写定义方法
    def __init__(self,name,age):
        # 希望直接调用父类的__init__ 来初始化父类中定义的属性
        # self._name = name
        # Animal.__init__(self,name) # 不推荐，耦合性过高，父类一换这里也要跟着改
        # super() 方法来获取当前类的父类，并且通过super返回对象调用父类方法时，不需要传self
        super().__init__(name)
        self._age = age
    
    # 如果子类中重写了父类的方法，则调用时触发的是子类的方法
    def run(self):
        print('%s它会跑'%(self._name))

    def bark(self):
        print('%s是只猫'%(self._name))

    @property
    def age(self):
        return self._age

    @age.setter
    def set_age(self,age):
        if age > 0:
            self._age = age

cat1 = Cat('虎妹',6)
cat1.run() # 虎妹它会跑
cat1.sleep() # 虎妹是动物，它会睡觉
cat1.bark() # 虎妹是只猫
print(cat1.name) # 虎妹
print(cat1.age) # 6

# 如果不指定父类，那么默认继承object

# 多重继承（不推荐）
# 类名.__bases__ 这个属性可以获取当前类的所有父类
class A(object):
    def test(self):
        print('AAA')

class B(A):
    def test(self):
        print('BBB')

class C(B):
    def test(self):
        print('CCC')

print(C.__bases__) # (<class '__main__.B'>,)
print(B.__bases__) # (<class '__main__.A'>,)

class A1(object):
    def test(self):
        print('AAA111')

class B1(object):
    def test(self):
        print('BBB111')

class C1(A1,B1):
    def test(self):
        print('CCC111') 

class D(C1,A1,B1):
    '''
    如果父类写的是A1,B1,C1，会报错：Cannot create a consistent method resolution order (MRO) for bases A1, B1, C1
    原因是继承顺序错了
    若B继承A，C要继承A和B，则需将B写在前面，A写在后面,这里C1 要写在A1 和 B1前面
    这里A1 和 B1 其实是可以省略不写的
    '''
    pass

print(C1.__bases__) # (<class '__main__.A1'>, <class '__main__.B1'>)
c1 = C1()
c1.test() # AAA111 优先调用第一个父类的方法
d = D()
d.test() 
# 多重继承的方法查找逻辑：（已经找过的类不会再找）
# 先从自身查找test,没有->
# C1（第一个父类）,没有->
# C1的第一个父类，没有->
# C1(第二个父类),没有->
# D的第二个父类->
# ...以此类推，直到最后还是没有，则报错

# 多态: 面向对象的三大特征之一
# 指多种形态、
class E:
    def __init__(self,name):
        self._name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self,name):
        self._name = name

class F:
    def __init__(self,name):
        self._name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self,name):
        self._name = name

e = E('孙悟空')
f = F('猪八戒')

# 定义一个函数，只要对象obj中含有name属性，都可以作为参数传递。就是多态
def sayHello(obj):
    print('%s你好！'%(obj.name))
sayHello(e) # 孙悟空你好！
sayHello(f) # 猪八戒你好！

# 类中的方法是属性
class MyClassDemo :
    # 类属性：直接在类中定义的属性
    # 可通过类或类的实例访问
    # 只能通过类对象来修改，实例修改的只是实例的属性
    count = 0

    # 实例方法，以self作为第一个参数的方法都是实例方法
    # 可以通过实例和类调用
    #   实例调用时，会将调用对象作为self自动传入
    #   类调用时，不会自动传入self
    def __init__(self):
        # 实例属性，通过实例对象添加的属性属于实例属性
        # 只能通过实例访问和修改，类对象无法访问修改
        self.name = 'xxx'

    # 实例方法
    def test(self):
        print('...')

    # 类方法
    # 在类内部使用@classmethod 来修饰的方法属于类方法
    # 第一个参数是cls,也会被自动传递，cls就是当前的类对象
    # 可以通过类调用，也可以通过实例调用
    @classmethod
    def test2(cls):
        print(cls)

    # 静态方法：一般都是一些工具方法
    # 在类内部使用@staticmethod 来修饰的方法属于静态方法
    # 不需要指定任何参数，可通过类或示例调用
    # 基本上和当前类无关，只是保存到当前类中的一个函数
    @staticmethod
    def test3():
        print('我是静态方法')
    
    # __del__是一个特殊方法，他会在对象被垃圾回收前被调用（不推荐）
    def __del__(self):
        print('MyClassDemo()对象被垃圾回收了')

mc1 = MyClassDemo() 

mc1.test() # 等价于 MyClassDemo.test(mc1)
MyClassDemo.test(mc1) 

MyClassDemo.test2() # <class '__main__.MyClassDemo'>
mc1.test2()  # <class '__main__.MyClassDemo'>
mc1.test3() # 我是静态方法
MyClassDemo.test3() # 我是静态方法
mc1 = None

# 垃圾回收
# Python中会自动回收垃圾

# 特殊方法，也称为魔术方法
# 都是以__开头
class SpecialMethod:
    def __init__(self,name,age):
        self._name = name
        self._age = age

    # 定义__str__方法可以改变打印对象的返回值
    def __str__(self):
        return self._name

    # 定义__str__方法可以改变打印对象的返回值,可以在将对象转化为字符串时调用
    def __str__(self):
        return self._name
    
    # 对当前对象使用repr()函数时调用
    # 指定对象在'交互模式'中直接输出的效果(print函数)
    def __repr__(self):
        return self._name

    # object.__lt__(self, other) 小于
    # object.__le__(self, other) 小于等于
    # object.__eq__(self, other) 等于
    # object.__ne__(self, other) 不等于
    # object.__gt__(self, other) 大于
    # object.__ge__(self, other) 大于等于
    # 例子：
    # 对象做大于比较的时候调用，该方法的返回值将会作为比较的结果
    def __gt__(self, other):
        return self._age > other._age
    
    # 通过bool 指定对象转换为布尔值的情况
    def __bool__(self):
        return self._age > 18
    
    # 运算相关的：
    # object.__add__(self, other) 加法
    # object.__sub__(self, other) 减法
    # object.__mul__(self, other) 乘法
    # object.__matmul__(self, other) 
    # object.__truediv__(self, other)
    # object.__floordiv__(self, other)
    # object.__mod__(self, other)
    # object.__divmod__(self, other)
    # object.__pow__(self, other[, modulo])
    # object.__lshift__(self, other)
    # object.__rshift__(self, other)
    # object.__and__(self, other)
    # object.__xor__(self, other)
    # object.__or__(self, other)
    @property
    def name(self):
        return self._name

sm = SpecialMethod('神秘人',18)
sm2 = SpecialMethod('神秘人2',19)
# print(sm) # <__main__.SpecialMethod object at 0x0000020C284F7620>
# 打印一个对象时，实际上打印的是对象中的特殊方法： __str__ 的返回值
print(sm) # 神秘人
print(repr(sm)) # 神秘人
print(sm > sm2) # False
print(bool(sm)) # False
print(bool(sm2)) # True

if sm :
    print('%s已经成年'%(sm.name))
else:
    print('%s未成年'%(sm.name)) # 神秘人未成年