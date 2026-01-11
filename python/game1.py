# 唐僧大战白骨精
# 欢迎界面
print('=============== 欢迎来到游戏《唐僧大战白骨精》 ===============')
print('请选择你的身份:')
print('\t1.唐僧')
print('\t2.白骨精')
player = input('请选择(1-2)：')
print('-'*47)
# 身份确定
if player == '1' :
    print('你已选择唐僧，游戏即将开始')
elif player == '2' :
    print('你已选择白骨精，系统自动为你分配唐僧，游戏即将开始')
    player = 1
else :
    print('选择错误！系统自动为你分配唐僧，游戏即将开始')
    player = 1
# 玩家和boss初始值
playerAttack = 2 # 玩家攻击力
playerHp = 2 # 玩家生命值
bossAttack = 10
bossHp = 50
print('-'*47)
print(f'你的身份是->唐僧，你的攻击力是：{playerAttack} 你的生命值是：{playerHp}')
print('-'*47)
# 选择操作
operate = 0
while operate == 0 :
    print('请选择你要做的操作:')
    print('\t1.练级')
    print('\t2.打Boss')
    print('\t3.逃跑')
    choose = input('请选择(1-3)：')
    print('-'*47)
    # 练级增加玩家攻击和生命值
    if choose == '1': 
        playerAttack += 1
        playerHp += 2
        print(f'你的身份是->唐僧，你的攻击力是：{playerAttack} 你的生命值是：{playerHp}')
        print('-'*47)
        continue
    elif choose == '2': 
        # 
        begin = 0
        while playerHp > 0 and bossHp >0 :
            if begin % 2 == 0:
                bossHp -= playerAttack
                print('你攻击boos,伤害',playerAttack,'点，Boss血量还剩',bossHp)
            else:
                playerHp -= bossAttack
                print('boos攻击你,伤害',bossAttack,'点，你的血量还剩',playerHp)
            begin +=1
        if playerHp > 0 : 
            print('-'*47)
            print('你赢啦！')
            break
        else: 
            print('-'*47)
            print('再接再厉！')
            again = input('是否重新再来一次?Yes or No：')
            if again == 'Y' or  again == 'y': 
                playerAttack = 2 # 玩家攻击力
                playerHp = 2 # 玩家生命值
                bossAttack = 10
                bossHp = 50
                print(f'你的身份是->唐僧，你的攻击力是：{playerAttack} 你的生命值是：{playerHp}')
                print('-'*47)
                continue
            else :
                break
    elif choose == '3':
        print('你怎么跑了=-=')
        print('-'*47)
        break
    else: 
        print('输入有误请重新选择')
        print('-'*47)
        continue
print('==================== 游戏结束 =====================')

