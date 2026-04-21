import random
import matplotlib.pyplot as plt

matrix = [[], [], [], [], [], [], [], []]
score_matrix = [[0], [0], [0], [0], [0], [0], [0], [0]]
color_list = ['red', 'blue', 'green', 'black', 'yellow', 'purple', 'orange', 'pink']
punish_list = [0, 0, 0, 0, 0, 0, 0, 0]

# 随机开局
def random_start():
    return bool(0.1 + round(random.random()))

# 永远合作
def always_cooperation(lst):
    return True

# 永远背叛
def always_betray(lst):
    return False

# 复读上一个对手做法
def repeater(lst):
    if lst == []:
        return random_start()
    return lst[-1][-1]

# 反复横跳
def jump(lst):
    if lst == []:
        return random_start()
    return not lst[-1][-2]

# 一旦被背叛，再也不合作
def brokenheart(lst):
    if lst == []:
        return random_start()
    else:
        return all(lst[-1])

# 随机操作
def randomchoice(lst):
    return bool(round(random.random()))

# 更容易原谅的复读机
def harmer_repeater(lst):
    if lst == []:
        return random_start()
    if lst[-1][-1]:
        return True
    else:
        return bool(round(0.6 * random.random()))

# 反复读机
def inversor(lst):
    if lst == []:
        return not random_start()
    else:
        return not(lst[-1][-1])

# 将玩家与策略绑定
def strategy_choose(index, strategy):
    def helper():
        return [index, strategy(matrix[index])]
    return helper    


def multigame(*args, times):
    ''' 
    多次进行游戏，用matrix记录每个玩家历史game，score matrix记录得分曲线，punishlist为惩罚因子列表，
    背叛会逐渐失去信任
    '''
    for _ in range(times):
        index1, index2 = random.sample(range(len(args)), 2)
        lst1, lst2 = args[index1], args[index2]
        matrix[lst1[0]].append((bool(round(lst1[1] - punish_list[index2]*random.random())), lst2[1]))
        matrix[lst2[0]].append((bool(round(lst2[1] - punish_list[index1]*random.random())), lst1[1]))
        if lst1[0] == False:
            punish_list[index1] += 1
        else:
            punish_list[index1] = max(0, punish_list[index1] - 0.1)
        if lst2[0] == False:
            punish_list[index2] += 0.2
        else:
            punish_list[index2] = max(0, punish_list[index2] - 1)

        for i in range(len(args)):
            if i == index1 or i == index2:
                score_matrix[i].append(score_matrix[i][-1] + transition(matrix[i]))
            else:
                score_matrix[i].append(score_matrix[i][-1])

# 将历史game转换为得分
def transition(lst):
    tpl = lst[-1]
    if tpl[0] == True and tpl[1] == True:
        score = 3
    if tpl[0] == True and tpl[1] == False:
        score = -5
    if tpl[0] == False and tpl[1] == True:
        score = 5
    if tpl[0] == False and tpl[1] == False:
        score = 0
    return score

strategy_list = [always_cooperation, always_betray, repeater, jump, brokenheart, randomchoice, harmer_repeater, inversor]

Player1 = strategy_choose(0, strategy_list[0])()
Player2 = strategy_choose(1, strategy_list[1])()
Player3 = strategy_choose(2, strategy_list[2])()
Player4 = strategy_choose(3, strategy_list[3])()
Player5 = strategy_choose(4, strategy_list[4])()
Player6 = strategy_choose(5, strategy_list[5])()
Player7 = strategy_choose(6, strategy_list[6])()
Player8 = strategy_choose(7, strategy_list[7])()

# 绘制得分曲线
def all_in_one(*args, time):
    multigame(*args, times=time)
    for i in range(len(args)):
        print(score_matrix[i][-1])
    print(f'punish list:{punish_list}')
    plt.ylabel('score')
    plt.xlabel('times')
    for i in range(len(args)):
        plt.plot(range(time+1),score_matrix[i],label=f'{strategy_list[i].__name__}',color=color_list[i])
    plt.grid(True)
    plt.legend()
    plt.show()


all_in_one(Player1, Player2, Player3, Player4, Player5, Player6, Player7, Player8, time=2000)
