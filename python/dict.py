# 字典 新的数据结构，键值对解构。也称为映射(mapping)
# 类似 JS 中的object
# 字典中可以保存多个对象，每个对象都有一个唯一的key, 
# {} 来创建字典
d = {}
print(d) # {}
# 字典的key可以使任意的不可变对象(int/str/bool/tuple...),
d = {
    'name':'孙悟空',
    'name':'猪八戒'
}
print(d, type(d)) # {'name': '猪八戒'}  <class 'dict'>

# 通过key获取值
print(d['name'])
# print(d.name)  'dict' object has no attribute 'name'
# print(d['hello'])  # 健不存在 会报错'dict' object has no attribute 'name'

# 字典的操作
# dict()创建字典
d = dict(name = '孙悟空',age = 18,gender = '男')
print(d) # {'name': '孙悟空', 'age': 18, 'gender': '男'}

# 也可以将一个包含有双值序列的序列转换为字典
# 双值序列：序列中只有两个值，eg : [1,2]、('a',3)、'ab'
# 子序列：如果序列中的元素也是序列，那么我们称这个元素为子序列
# [(1,2),(3,5)]
d = dict([('name','孙悟空'),('age',18)])
print(d,type(d)) # {'name': '孙悟空', 'age': 18} <class 'dict'>

# len() 获取字典中的键值对个数
print(len(d)) # 2

# in 和 not in 检查字典中是否包含指定的健
print('hello' in d) # False
print('name' in d) # True
print('name' not in d) # False

# get(key[,default]) 根据健来获取字典中的值，健不存在不会报错返回默认值None
print(d.get('name')) # 孙悟空
print(d.get('hello')) # None
print(d.get('hello','默认值')) # 默认值

# 修改字典,健存在则覆盖，不存在则添加
d['name'] = '猪八戒'
d['address'] = '高老庄'
print(d) # {'name': '猪八戒', 'age': 18, 'address': '高老庄'}

# setdefault(key[,default]) 用来添加key-value
# 如果key已经存在，则返回key的值，不会做任何操作，否则添加key并设置value
res = d.setdefault('name','沙僧')
print(res) # 猪八戒
print(d) # {'name': '猪八戒', 'age': 18, 'address': '高老庄'}
res = d.setdefault('gender','男')
print(res) # 男
print(d) # {'name': '猪八戒', 'age': 18, 'address': '高老庄', 'gender': '男'}

# update([other])
# 将其他字典中的key-value添加到当前字典中
# 如果有重复的key,其他字典中的值会替换当前的
d = {'a':1,'b':2}
d2 = {'c':3,'d':4,'a':5,'e':6,'f':7}
d.update(d2)
print(d) # {'a': 5, 'b': 2, 'c': 3, 'd': 4, 'e': 6, 'f': 7}

# del 删除字典中的key-value
del d['a']
del d['b']
# del d['z']  KeyError: 'z'
print(d) # {'c': 3, 'd': 4, 'e': 6, 'f': 7}

# popitem() 随机删除字典中的一个键值对，一般都会删除最后一个键值对，并返回被删除的键值对(元组)
# 当字典为空时，会报错 'popitem(): dictionary is empty'
d.popitem()
print(d) # {'c': 3, 'd': 4, 'e': 6}
res = d.popitem()
print(d) # {'c': 3, 'd': 4}
print(res) # ('e', 6)

# pop(key[,default]) 删除指定的键值对，并返回被删除的值，
res = d.pop('c')
print(d) # {'d': 4}
print(res) # 3
# d.pop('z')  KeyError: 'z'
# 指定了默认值，再删除不会报错，而是直接返回默认值
res = d.pop('z','这是默认值')
print(d) # {'d': 4}
print(res) # 这是默认值

# clear() 清空字典所有的键值对
d.clear()
print(d) # {}

# copy() 浅复制字典
# 
d = {'a':1,'b':2,'c':3}
d2 = d # 这是d2 和 d 是同一个对象
print(d,id(d))   # {'a': 1, 'b': 2, 'c': 3} 2153420944896
print(d2,id(d2)) # {'a': 1, 'b': 2, 'c': 3} 2153420944896

# d3 和 d 是独立的，不会相互影响
d3 = d.copy()
print(d,id(d))   # {'a': 1, 'b': 2, 'c': 3} 2153420944896
print(d3,id(d3)) # {'a': 1, 'b': 2, 'c': 3} 2213084707072

# 注意：浅复制会简单的复制对象内部的值，如果值也是一个可变对象，这个可变对象不会被复制
d = {'a':{'name':'孙悟空','age':18},'b':2,'c':3}
d2 = d.copy()
d2['a']['name'] = '猪八戒'
print('d=',d,id(d),id(d['a']))    # d= {'a': {'name': '猪八戒', 'age': 18}, 'b': 2, 'c': 3} 2081019128256 2009900955456
print('d2=',d2,id(d2),id(d2['a'])) # d2= {'a': {'name': '猪八戒', 'age': 18}, 'b': 2, 'c': 3} 2081019641600 2009900955456
# d['a] 和 d2['a] 的id 是一样的

# 字典的遍历
# keys() 返回一个序列，序列中保存字典所有的健
d = {'name': '猪八戒', 'age': 18, 'address': '高老庄', 'gender': '男'}
print(d.keys()) # dict_keys(['name', 'age', 'address', 'gender'])
for k in d.keys() :
    print(k,d[k])

# values() 返回一个序列，序列中保存字典所有的值
print(d.values()) # dict_values(['猪八戒', 18, '高老庄', '男'])
for v in d.values() :
    print(v)
# items() 返回一个序列，序列中包含双值子序列
# 双值分别是 字典中的key 和 value
print(d.items()) # dict_items([('name', '猪八戒'), ('age', 18), ('address', '高老庄'), ('gender', '男')])
for k,v in d.items() :
    print(k,v)