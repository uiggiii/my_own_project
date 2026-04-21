add = lambda x, y:x + y
sub = lambda x, y:x - y
times = lambda x, y:x * y
divide = lambda x, y:x / y

func_list = [add, sub, times, divide]

# 打印调用的函数名
def print_function_name(f):
    def help(str):
        print(f.__name__)
        return f(str)
    return help

# 逆推时移项需要改变符号
@print_function_name
def correct_symbol_inverse(str):
    if str == 'add':
        return 'sub'
    if str == 'sub':
        return 'add'
    if str == 'times':
        return 'divide'
    if str == 'divide':
        return 'times'
    else:
        return ''


func_matrix = []

# 存储所有四则运算可能
def all_arrange():
    for f1 in func_list:
        for f2 in func_list:
            for f3 in func_list:
                for f4 in func_list:
                    new_list = [f1, f2, f3, f4]
                    func_matrix.append(new_list)

all_arrange()

# 对a,b,c,d四个数进行排列
def arrange(a, b, c, d, matrix):
    num_list = [a, b, c, d]
    for m in range(4):
         for n in range(4):
            if m == n:
              pass
            else:
              for k in range(4):
                if m == k or n == k:
                   pass
                else:
                    new_list = [num_list[m], num_list[n], num_list[k], num_list[6-m-n-k]]
                    matrix.append(new_list)


# 从24点逆推到0
def check_24(fuc_li, list):
    inf_list = list
    target = 24
    while len(inf_list):
        for fu in fuc_li:
            target = fu(target, inf_list.pop())
    if abs(target) < 1e-6:
        return True
    else:
        return False

check_24 = check(24)

#打印计算过程
def find_24(a, b, c, d):
    assert type(a) == type(b) == type(c) == type(d) == int, 'you must input integers'
    num_matrix = []
    arrange(a, b, c, d, num_matrix)
    for list in num_matrix:
        num_li = list
        for fuc_li in func_matrix:
            if check_24(fuc_li, num_li):
                fuck_li =[correct_symbol_inverse(fu) for fu in fuc_li]
                print(f'{list[0]} {fuck_li[3]} {list[1]} {fuck_li[2]} {list[2]} {fuck_li[1]} {list[1]} {fuck_li[0]} {list[3]}')
            


find_24(1, 2, 3, 4)