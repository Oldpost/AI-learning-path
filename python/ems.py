# EMS 操作系统
# 欢迎界面
print('=============== 欢迎使用员工管理系统 ===============')
out = 0
# 员工列表
emList = [
    '\t孙悟空\t100\t男\t花果山',
    '\t虎妹\t6\t母\t重庆',
    '\t猪八戒\t80\t男\t高老庄',
    '\t白骨精\t60\t男\t盘丝洞',
]
# 循环操作
while out == 0 :
    print('请选择要做的操作:')
    print('\t1.查询员工')
    print('\t2.添加员工')
    print('\t3.删除员工')
    print('\t4.退出系统')
    operate = input('请选择(1-4)：')
    print('-' * 42)
    if operate == '1':
        # 查询员工
        n = 1
        print('序号\t姓名\t年龄\t性别\t住址')
        for s in emList:
            print(f'{n}{s}')
            n += 1
        print('-' * 42)
    elif operate == '2':
        name = input('请输入姓名：')
        age = input('请输入年龄：')
        gender = input('请输入性别：')
        adress = input('请输入地址：')
        print('-' * 42)
        print('将以下人员加入员工列表')
        print('姓名\t年龄\t性别\t住址')
        print(f'{name}\t{age}\t{gender}\t{adress}')
        print('-' * 42)
        confirm = input('是否确认该操作[Y/N]：')
        if confirm == 'Y' or confirm == 'y':
            emList.append(f'\t{name}\t{age}\t{gender}\t{adress}')
            print('添加成功！')
            print('-' * 42)
        else : 
            print('取消添加！')
            print('-' * 42)
    elif operate == '3':
        # 是否执行完毕删除操作
        deleted = False
        while deleted == False:  
            ems = ''
            i = 1
            for s in emList :
                index = s.index('\t',1)
                ems = f'{ems} {i}.{s[1:index]}'
                i += 1
            print(f'员工序号：{ems}')
            num = int(input(f'请选择删除的员工序号[{1}-{len(emList)}]: '))
            print('-' * 42)
            if 1 <= num <= len(emList) :
                print('将删除以下人员：')
                print('序号\t姓名\t年龄\t性别\t住址')
                print(f'{num}\t{name}\t{age}\t{gender}\t{adress}')
                delConfirm = input('删除后不可恢复，是否确定删除[Y/N]：')
                if delConfirm == 'Y' or delConfirm == 'y' :
                    emList.pop(num-1)
                    print('删除成功！')
                    print('-' * 42)
                    deleted = True
                else :
                    print('取消删除！')
                    print('-' * 42)
                    deleted = True
            else: 
                print('输入错误，请重新选择！')
                print('-' * 42)
    elif operate == '4':
        out = 1
    else :
        print('输入错误，请重新选择：')
        print('-' * 42)
print('欢迎使用，再见！')
print('='* 15,' 退出系统 ','='* 15)