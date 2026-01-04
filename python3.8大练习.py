# -*- coding: utf-8 -*-
"""
Python 基础语法全攻略
章节结构：
第一章：语言基础
第二章：基础语法
第三章：基础数据类型
第四章：组合数据类型
第五章：程序控制结构
第六章：函数与模块
第七章：文件和数据结构
第八章：Python的标准库
第九章：第三方库
第十章：面向对象
"""

# ==================== 第一章：语言基础 ====================
"""
【核心知识点】
1. Python的起源与特点
2. Python的运行方式
3. 环境搭建与版本管理
4. 第一个Python程序
"""

# 1.1 Python的起源与特点（扩展知识）
"""
- 起源：1989年由荷兰程序员Guido van Rossum设计，1991年发布第一个版本
- 核心特点：
✅ 解释型语言：无需编译，逐行执行（对比C/C++的编译型）
✅ 跨平台：Windows/Linux/macOS均可运行
✅ 语法简洁：接近自然语言，开发效率高
✅ 动态类型：变量无需声明类型，赋值即定义
✅ 多范式：支持面向对象、面向过程、函数式编程
✅ 丰富的生态：内置库+第三方库覆盖几乎所有领域
- 应用场景：Web开发、数据分析、人工智能、自动化运维、游戏开发等
"""
print("===== 第一章：语言基础 =====")

# 1.2 Python的运行方式
"""
- 交互式运行：命令行输入python/python3进入解释器，逐行执行代码
- 脚本运行：将代码保存为.py文件，通过python 文件名.py运行
- 集成环境运行：PyCharm/VS Code/Jupyter Notebook等
"""
# 示例：交互式运行演示（模拟）
interactive_demo = """
>>> print("Hello Python")  # 交互式输入
Hello Python              # 输出结果
>>> 1 + 2 * 3             # 直接计算表达式
7
"""
print("1.2 Python运行方式示例：")
print(interactive_demo)

# 1.3 环境搭建与版本管理（扩展知识）
"""
- 官方下载：https://www.python.org/downloads/
- 版本选择：
✅ Python2：2020年停止维护，仅兼容老项目
✅ Python3：主流版本（3.8+为稳定版）
- 虚拟环境：避免包版本冲突
> venv（内置）：python -m venv 虚拟环境名
> conda（数据分析常用）：conda create -n env_name python=3.9
- 版本查看：python --version / python3 --version
"""

# 1.4 第一个Python程序
print("1.4 第一个Python程序：")
print("Hello, Python!")  # 输出语句：最基础的Python代码
# 扩展：编码声明（文件开头的# -*- coding: utf-8 -*-）
# 作用：指定文件编码格式，避免中文乱码（Python3默认UTF-8，仍建议声明）

print("\n" + "="*60 + "\n")

# ==================== 第二章：基础语法 ====================
"""
【核心知识点】
1. 注释
2. 标识符与关键字
3. 变量与赋值
4. 缩进规则
5. 语句与代码块
6. 输入输出
"""

print("===== 第二章：基础语法 =====")

# 2.1 注释（扩展知识）
# """
# 单行注释：以#开头，仅注释当前行
# 多行注释：用'''或"""包裹，可注释多行
# 文档注释：函数/类/模块开头的多行注释，可通过__doc__访问
# 作用：
# 解释代码功能，提高可读性
# 调试时临时注释代码
# 生成API文档（如sphinx工具）
# """
# 单行注释示例
a = 10  # 定义变量a，赋值为10

# 多行注释示例
'''
这是多行注释
可以写多行内容
'''

"""
文档注释示例
用于函数/类的说明
"""
def demo_func():
    """这是函数的文档注释"""
    pass
print("2.1 文档注释访问：", demo_func.__doc__)

# 2.2 标识符与关键字
"""
- 标识符：变量/函数/类等的命名规则
  ✅ 由字母、数字、下划线组成
  ✅ 不能以数字开头
  ✅ 区分大小写（如Name和name是不同变量）
  ✅ 不能使用关键字
  ✅ 建议：见名知意（如user_name而非x1）、小写+下划线（PEP8规范）
- 关键字：Python保留的特殊单词（共35个）
  示例：if、else、for、while、def、class、import等
- 扩展：查看所有关键字
"""
import keyword
print("2.2 Python关键字列表：", keyword.kwlist)
# 错误示例（不可运行）：123abc = 10  # 数字开头，非法标识符

# 2.3 变量与赋值（扩展知识）
# """
# - 变量本质：指向内存中数据的引用（标签）
# - 赋值规则：变量名 = 值
# - 特殊赋值：
# 多变量赋值：a = b = c = 10（所有变量指向同一内存地址）
# 解包赋值：x, y = 10, 20（x=10，y=20）
# 交换变量：x, y = y, x（无需临时变量）
# 扩展解包：a, *b, c = [1,2,3,4]（a=1，b=[2,3]，c=4）
# - 内存管理：Python自动垃圾回收（引用计数为0时释放内存）
# """
print("2.3 变量赋值示例：")
# 多变量赋值
a = b = c = 10
print("多变量赋值：a={}, b={}, c={}".format(a, b, c))

# 解包赋值
x, y = 10, 20
print("解包赋值：x={}, y={}".format(x, y))

# 交换变量
x, y = y, x
print("交换变量后：x={}, y={}".format(x, y))

# 扩展解包
a, *b, c = [1, 2, 3, 4]
print("扩展解包：a={}, b={}, c={}".format(a, b, c))

# 2.4 缩进规则（扩展知识）
# """
# 核心：用缩进表示代码块（替代C/C++的{}）
# 规范：4个空格（PEP8），禁止混用空格和制表符
# 缩进级别：
# 同一代码块缩进必须一致
# 子代码块比父代码块多一层缩进
# 错误：IndentationError（缩进错误）是新手最常见错误
# """
# 示例：缩进正确的代码
print("2.4 缩进示例：")
if True:
    print("正确缩进")  # 与if同一级别，缩进4空格
    if True:
        print("嵌套缩进")  # 内层缩进8空格

# 2.5 语句与代码块
# """
# 单行语句：一行完成一个逻辑（如a = 10）
# 多行语句：
# 换行符分隔
# 反斜杠\连接多行：total = 1 + 2 + \
#                           3 + 4
# 括号内自动换行：total = (1 + 2 +
#                               3 + 4)
# 代码块：缩进相同的一组语句（如if/for/def内的代码）
# """
# 多行语句示例
total = 1 + 2 + \
        3 + 4
print("2.5 多行语句：total={}".format(total))

# 2.6 输入输出（扩展知识）
# """
# - 输出：print()函数
#   基本用法：print(内容1, 内容2, ...)
#   分隔符：print(1, 2, sep=",")（默认sep=" "）
#   结束符：print(1, end="")（默认end="\n"）
#   格式化：
#     > 旧式："%s年龄%d" % ("张三", 20)
#     > format："{0}年龄{1}".format("张三", 20)
#     > f-string（Python3.6+）：f"{name}年龄{age}"（推荐）
# - 输入：input()函数
#   接收用户输入，返回字符串
#   类型转换：int(input()) / float(input())
#   扩展：eval(input())（执行输入的表达式，慎用！）
# """
print("2.6 输入输出示例：")
# 格式化输出
name = "张三"
age = 20
print("旧式格式化：%s年龄%d" % (name, age))
print("format格式化：{0}年龄{1}".format(name, age))
print("f-string格式化：{}年龄{}".format(name, age))

# 输入示例（模拟）
input_demo = """
请输入你的名字：张三
请输入你的年龄：20
你好，张三！你20岁了。
"""
print(input_demo)

print("\n" + "="*60 + "\n")

# ==================== 第三章：基础数据类型 ====================
"""
【核心知识点】
1. 数字类型（int/float/complex）
2. 字符串类型（str）
3. 布尔类型（bool）
4. 空类型（NoneType）
5. 类型转换与判断
"""

print("===== 第三章：基础数据类型 =====")

# 3.1 数字类型（扩展知识）
# """
# - 整数（int）：
#   ✅ 范围：无大小限制（对比C语言的int有长度限制）
#   ✅ 进制：十进制（10）、二进制（0b10）、八进制（0o10）、十六进制（0x10）
#   ✅ 运算：+ - * / // % **（加、减、乘、除、整除、取余、幂）
# - 浮点数（float）：
#   ✅ 表示：3.14 / 3.14e2（科学计数法）
#   ✅ 精度问题：0.1 + 0.2 ≈ 0.30000000000000004（二进制存储导致）
#   ✅ 解决：使用decimal模块（高精度小数）
# - 复数（complex）：
#   ✅ 表示：3 + 4j（实部+虚部）
#   ✅ 应用：科学计算、信号处理
# """
print("3.1 数字类型示例：")
# 整数进制
print("二进制0b10 =", 0b10)
print("八进制0o10 =", 0o10)
print("十六进制0x10 =", 0x10)

# 浮点数精度问题
print("0.1 + 0.2 =", 0.1 + 0.2)
# 高精度小数
from decimal import Decimal
print("Decimal('0.1') + Decimal('0.2') =", Decimal('0.1') + Decimal('0.2'))

# 复数
c = 3 + 4j
print("复数{}的实部：{}，虚部：{}".format(c, c.real, c.imag))

# 3.2 字符串类型（扩展知识）
# """
# - 定义：单引号/双引号/三引号包裹的字符序列
# - 特性：
#   ✅ 不可变：字符串创建后无法修改单个字符
#   ✅ 有序：支持索引（s[0]）和切片（s[1:3]）
# - 核心操作：
#   ✅ 拼接：+（"a" + "b"）
#   ✅ 重复：*（"a" * 3）
#   ✅ 索引：s[0]（正向）/ s[-1]（反向）
#   ✅ 切片：s[start:end:step]（左闭右开，step为步长）
#   ✅ 常用方法：
#     > 大小写：upper()/lower()/capitalize()
#     > 替换：replace(old, new)
#     > 分割：split(sep)
#     > 连接：join(iterable)
#     > 去除空白：strip()/lstrip()/rstrip()
# - 编码：
#   ✅ ASCII：128个字符（英文）
#   ✅ Unicode：全球字符（Python3默认）
#   ✅ UTF-8：Unicode的压缩编码（常用）
# """
print("3.2 字符串类型示例：")
s = "Hello Python"
print("原字符串：", s)
print("索引s[0]：", s[0])
print("反向索引s[-1]：", s[-1])
print("切片s[0:5]：", s[0:5])
print("步长切片s[::2]：", s[::2])
print("大写：", s.upper())
print("替换：", s.replace("Python", "World"))
print("分割：", s.split(" "))
print("连接：", "-".join(["a", "b", "c"]))

# 3.3 布尔类型（扩展知识）
# """
# - 取值：True（1）/ False（0）
# - 运算：and/or/not（与/或/非）
# - 布尔判断（隐式转换）：
#   ✅ 假值：0/"" / [] / {} / None / False
#   ✅ 真值：非0数字/非空字符串/非空容器/True
# - 短路运算：
#   ✅ and：第一个为假则返回第一个，否则返回第二个
#   ✅ or：第一个为真则返回第一个，否则返回第二个
# """
print("3.3 布尔类型示例：")
print("True and False =", True and False)
print("True or False =", True or False)
print("not True =", not True)
print("0的布尔值：", bool(0))
print("非空字符串的布尔值：", bool("abc"))
# 短路运算
print("短路运算1：", 0 and 10)  # 返回0
print("短路运算2：", 10 or 0)   # 返回10

# 3.4 空类型（NoneType）
# """
# - 取值：None（唯一值）
# - 作用：
#   ✅ 表示空值（无数据）
#   ✅ 初始化变量（如temp = None）
#   ✅ 函数无返回值时默认返回None
# - 注意：None != 0/"" / []（None是独立类型）
# """
print("3.4 空类型示例：")
x = None
print("x = None的类型：", type(x))
print("None == 0？", None == 0)

# 3.5 类型转换与判断
# """
# - 类型判断：
#   ✅ type(obj)：返回对象类型（如type(10) → int）
#   ✅ isinstance(obj, type)：判断对象是否为指定类型（推荐，支持继承）
# - 类型转换：
#   ✅ int(x)：转为整数（int("10") → 10）
#   ✅ float(x)：转为浮点数（float(10) → 10.0）
#   ✅ str(x)：转为字符串（str(10) → "10"）
#   ✅ bool(x)：转为布尔值（bool(0) → False）
# """
print("3.5 类型转换与判断示例：")
num = 10
print("type(num) =", type(num))
print("isinstance(num, int) =", isinstance(num, int))
print("str(num) =", str(num))
print("bool('') =", bool(''))

print("\n" + "="*60 + "\n")

# ==================== 第四章：组合数据类型 ====================
"""
【核心知识点】
1. 列表（list）
2. 元组（tuple）
3. 字典（dict）
4. 集合（set）
5. 推导式
"""

print("===== 第四章：组合数据类型 =====")

# 4.1 列表（list）（扩展知识）
# """
# - 定义：[]包裹的有序、可变序列
# - 特性：
#   ✅ 有序：支持索引、切片
#   ✅ 可变：可增删改元素
#   ✅ 元素类型：任意类型（可混合）
# - 核心操作：
#   ✅ 增：append()/insert()/extend()
#   ✅ 删：remove()/pop()/del/clear()
#   ✅ 改：lst[index] = value
#   ✅ 查：索引/切片/in操作
#   ✅ 排序：sort()（原地）/sorted()（新列表）
#   ✅ 反转：reverse()
# - 扩展：列表是可变对象（函数参数传递时会修改原列表）
# """
print("4.1 列表示例：")
lst = [1, 2, 3, "a", True]
print("原列表：", lst)
# 增
lst.append(4)
print("append(4)：", lst)
lst.insert(0, 0)
print("insert(0, 0)：", lst)
# 删
lst.remove("a")
print("remove('a')：", lst)
lst.pop()
print("pop()：", lst)
# 排序
lst_num = [3, 1, 2]
lst_num.sort()
print("sort()：", lst_num)

# 4.2 元组（tuple）（扩展知识）
# """
# - 定义：()包裹的有序、不可变序列
# - 特性：
#   ✅ 有序：支持索引、切片
#   ✅ 不可变：创建后无法修改元素（对比列表）
#   ✅ 元素类型：任意类型
#   ✅ 单元素元组：必须加逗号（(1,) 而非 (1)）
# - 优势：
#   ✅ 比列表更节省内存
#   ✅ 可作为字典的键（列表不行）
#   ✅ 可作为函数返回值（多返回值本质是元组）
# - 扩展：元组不可变指元素引用不可变，若元素是可变对象（如列表），其内容可改
# """
print("4.2 元组示例：")
t = (1, 2, 3, [4, 5])
print("原元组：", t)
print("索引t[0]：", t[0])
# 元组内的可变元素可修改
t[3].append(6)
print("修改元组内的列表：", t)
# 单元素元组
t_single = (1,)
print("单元素元组类型：", type(t_single))

# 4.3 字典（dict）（扩展知识）
# """
# - 定义：{}包裹的键值对（key: value）集合
# - 特性：
#   ✅ 无序（Python3.7+有序）：按插入顺序保存
#   ✅ 键唯一：重复键会覆盖
#   ✅ 键不可变：只能是字符串/数字/元组（列表不行）
#   ✅ 值任意：可任意类型
# - 核心操作：
#   ✅ 增/改：dict[key] = value
#   ✅ 删：del dict[key]/pop(key)/clear()
#   ✅ 查：dict[key]/dict.get(key, 默认值)（推荐get，避免KeyError）
#   ✅ 遍历：keys()/values()/items()
# - 扩展：
#   ✅ 默认字典：collections.defaultdict（避免KeyError）
#   ✅ 有序字典：collections.OrderedDict（Python3.7前需用）
# """
print("4.3 字典示例：")
d = {"name": "张三", "age": 20}
print("原字典：", d)
# 增/改
d["gender"] = "男"
print("添加gender：", d)
d["age"] = 21
print("修改age：", d)
# 查
print("d.get('name')：", d.get("name"))
print("d.get('score', 0)：", d.get("score", 0))  # 不存在返回默认值0
# 遍历
print("遍历items：")
for k, v in d.items():
    print(f"{k}: {v}")

# 4.4 集合（set）（扩展知识）
# """
# - 定义：{}包裹的无序、无重复元素集合
# - 特性：
#   ✅ 无序：无索引，无法通过下标访问
#   ✅ 无重复：自动去重
#   ✅ 元素不可变：只能是字符串/数字/元组
# - 核心操作：
#   ✅ 增：add()/update()
#   ✅ 删：remove()/discard()/pop()/clear()
#   ✅ 集合运算：交集(&)/并集(|)/差集(-)/对称差集(^)
# - 应用：
#   ✅ 去重：list(set(lst))
#   ✅ 关系判断：in/not in、子集/超集
# """
print("4.4 集合示例：")
s = {1, 2, 2, 3}
print("自动去重：", s)
# 集合运算
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print("交集s1&s2：", s1 & s2)
print("并集s1|s2：", s1 | s2)
print("差集s1-s2：", s1 - s2)
# 去重
lst_dup = [1, 2, 2, 3]
print("列表去重：", list(set(lst_dup)))

# 4.5 推导式（扩展知识）
# """
# - 定义：一行代码创建序列的简洁方式
# - 类型：
#   ✅ 列表推导式：[expr for item in iterable if condition]
#   ✅ 字典推导式：{k: v for item in iterable if condition}
#   ✅ 集合推导式：{expr for item in iterable if condition}
#   ✅ 生成器推导式：(expr for item in iterable if condition)（节省内存）
# - 优势：简洁、高效（比循环快）
# - 注意：避免嵌套过深（可读性差）
# """
print("4.5 推导式示例：")
# 列表推导式：1-10的偶数平方
lst_comp = [x**2 for x in range(1, 11) if x % 2 == 0]
print("列表推导式：", lst_comp)
# 字典推导式：数字到平方的映射
dict_comp = {x: x**2 for x in range(1, 6)}
print("字典推导式：", dict_comp)
# 生成器推导式
gen_comp = (x for x in range(1, 6))
print("生成器推导式：", list(gen_comp))

print("\n" + "="*60 + "\n")

# ==================== 第五章：程序控制结构 ====================
# """
# 【核心知识点】
# 1. 顺序结构
# 2. 分支结构（if/elif/else）
# 3. 循环结构（for/while）
# 4. 循环控制（break/continue/else）
# 5. 异常处理（try/except/else/finally）
# """

print("===== 第五章：程序控制结构 =====")

# 5.1 顺序结构
"""
- 定义：代码按从上到下顺序执行（默认结构）
- 特点：无分支、无循环，简单线性执行
"""
print("5.1 顺序结构示例：")
print("第一步：执行")
print("第二步：执行")
print("第三步：执行")

# 5.2 分支结构（扩展知识）
# """
# - 单分支：if condition: 代码块
# - 双分支：if condition: 代码块1 else: 代码块2
# - 多分支：if condition1: 代码块1 elif condition2: 代码块2 else: 代码块3
# - 嵌套分支：if内嵌套if
# - 三元表达式：value1 if condition else value2（简洁分支）
# - 扩展：match-case（Python3.10+）：模式匹配（替代复杂elif）
# """
print("5.2 分支结构示例：")
score = 85
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")
# 三元表达式
result = "成年" if 18 >= 18 else "未成年"
print("三元表达式：", result)
# match-case（Python3.10+）
num = 2
match num:
    case 1:
        print("一")
    case 2:
        print("二")
    case _:
        print("其他")

# 5.3 循环结构（扩展知识）
# """
# - for循环：
#   ✅ 遍历可迭代对象：for item in iterable: 代码块
#   ✅ range函数：range(start, end, step)（生成整数序列）
#   ✅ 遍历字典：for k, v in dict.items()
# - while循环：
#   ✅ 条件循环：while condition: 代码块
#   ✅ 无限循环：while True: 代码块（需break退出）
# - 循环效率：
#   ✅ for循环比while循环更高效（遍历可迭代对象）
#   ✅ 避免在循环内修改可迭代对象（如遍历列表时删除元素）
# """
print("5.3 循环结构示例：")
# for循环
print("for循环遍历range：")
for i in range(1, 4):
    print(i)
# while循环
print("while循环：")
count = 0
while count < 3:
    print(count)
    count += 1

# 5.4 循环控制（扩展知识）
# """
# - break：终止当前循环（跳出循环体）
# - continue：跳过当前迭代，进入下一次循环
# - else：循环正常结束（未被break终止）时执行
# - 扩展：
#   ✅ 嵌套循环：break/continue仅作用于当前循环
#   ✅ pass：空语句（占位符，无操作）
# """
print("5.4 循环控制示例：")
# break
print("break示例：")
for i in range(1, 6):
    if i == 3:
        break
    print(i)
# continue
print("continue示例：")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
# else
print("else示例：")
for i in range(1, 4):
    print(i)
else:
    print("循环正常结束")

# 5.5 异常处理（扩展知识）
# """
# - 异常：程序运行时的错误（如ZeroDivisionError/KeyError/TypeError）
# - 结构：
#   ✅ try：包裹可能出错的代码
#   ✅ except：捕获指定异常并处理
#   ✅ else：无异常时执行
#   ✅ finally：无论是否异常都执行（释放资源）
# - 异常类型：
#   ✅ 内置异常：ZeroDivisionError/KeyError/TypeError/ValueError等
#   ✅ 自定义异常：继承Exception类
# - 扩展：
#   ✅ 捕获所有异常：except Exception as e（不推荐，隐藏问题）
#   ✅ 异常链：raise Exception from e（保留原始异常）
# """
print("5.5 异常处理示例：")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("捕获异常：", e)
else:
    print("计算结果：", result)
finally:
    print("无论是否异常都执行")

# 自定义异常
class MyError(Exception):
    """自定义异常类"""
    pass

try:
    raise MyError("自定义异常")
except MyError as e:
    print("自定义异常：", e)

print("\n" + "="*60 + "\n")

# ==================== 第六章：函数与模块 ====================
  # """
  # 【核心知识点】
  # 1. 函数定义与调用
  # 2. 函数参数（位置/关键字/默认/不定长）
  # 3. 函数返回值
  # 4. 作用域（全局/局部/nonlocal/global）
  # 5. 高阶函数与匿名函数
  # 6. 模块与包
  # 7. 装饰器
  # """

print("===== 第六章：函数与模块 =====")

# 6.1 函数定义与调用（扩展知识）
  # """
  # - 定义：def 函数名(参数): 代码块 return 返回值
  # - 调用：函数名(参数)
  # - 文档字符串：函数开头的多行注释（__doc__）
  # - 函数本质：一等对象（可赋值、作为参数、作为返回值）
  # - 扩展：
  #   ✅ 递归函数：函数调用自身（需基线条件）
  #   ✅ 生成器函数：含yield语句（返回生成器）
  # """
print("6.1 函数定义与调用示例：")
# 普通函数
def add(a, b):
    """加法函数"""
    return a + b

print("add(1, 2) =", add(1, 2))
print("函数文档：", add.__doc__)

# 递归函数（阶乘）
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print("5! =", factorial(5))

# 6.2 函数参数（扩展知识）
  # """
  # - 位置参数：按顺序传递（def add(a, b): → add(1, 2)）
  # - 关键字参数：按参数名传递（add(b=2, a=1)）
  # - 默认参数：def add(a, b=0): → add(1)（b默认0）
  #   ✅ 注意：默认参数应为不可变对象（避免使用列表/字典）
  # - 不定长参数：
  #   ✅ *args：接收多个位置参数（元组）
  #   ✅ **kwargs：接收多个关键字参数（字典）
  # - 解包参数：
  #   ✅ *lst：解包列表为位置参数
  #   ✅ **d：解包字典为关键字参数
  # """
print("6.2 函数参数示例：")
# 默认参数
def power(x, n=2):
    return x**n

print("power(2) =", power(2))
print("power(2, 3) =", power(2, 3))

# 不定长参数
def print_args(*args, **kwargs):
    print("位置参数：", args)
    print("关键字参数：", kwargs)

print_args(1, 2, a=3, b=4)

# 6.3 函数返回值（扩展知识）
  # """
  # - 无返回值：默认返回None
  # - 单返回值：return value
  # - 多返回值：return a, b, c（本质返回元组）
  # - 扩展：
  #   ✅ 提前返回：函数内可多个return（执行到第一个return即结束）
  #   ✅ 返回函数：高阶函数（返回函数对象）
  # """
print("6.3 函数返回值示例：")
# 多返回值
def get_info():
    return "张三", 20, "男"

name, age, gender = get_info()
print("多返回值：", name, age, gender)

# 6.4 作用域（扩展知识）
  # """
  # - 局部作用域：函数内定义的变量（仅函数内可用）
  # - 全局作用域：函数外定义的变量（整个程序可用）
  # - nonlocal：修改嵌套函数的外层变量
  # - global：修改全局变量
  # - LEGB规则：查找变量顺序→局部(Local)→嵌套(Enclosing)→全局(Global)→内置(Built-in)
  # """
print("6.4 作用域示例：")
# 全局变量
x = 10
def func():
    # 局部变量
    x = 20
    print("局部x：", x)

func()
print("全局x：", x)

# global
def func_global():
    global x
    x = 30

func_global()
print("修改后全局x：", x)

# 6.5 高阶函数与匿名函数（扩展知识）
  # """
  # - 高阶函数：接收函数作为参数或返回函数
  #   ✅ 内置高阶函数：map()/filter()/reduce()
  # - 匿名函数：lambda 参数: 表达式（简化简单函数）
  #   ✅ 特点：无函数名、单行、只能表达式
  #   ✅ 应用：配合高阶函数使用
  # """
print("6.5 高阶函数与匿名函数示例：")
# map + lambda：列表元素平方
lst_map = list(map(lambda x: x**2, [1, 2, 3]))
print("map+lambda：", lst_map)

# filter + lambda：筛选偶数
lst_filter = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4]))
print("filter+lambda：", lst_filter)

# reduce + lambda：求和
from functools import reduce
total = reduce(lambda x, y: x + y, [1, 2, 3, 4])
print("reduce+lambda：", total)

# 6.6 模块与包（扩展知识）
  # """
  # - 模块：.py文件（包含函数/类/变量）
  #   ✅ 导入：import 模块名 / from 模块名 import 函数/类 / import 模块名 as 别名
  # - 包：包含__init__.py的目录（组织多个模块）
  #   ✅ 导入：from 包名 import 模块名 / from 包名.模块名 import 函数
  # - 扩展：
  #   ✅ __name__ == "__main__"：模块作为主程序运行时执行
  #   ✅ sys.path：模块搜索路径
  #   ✅ 相对导入：from . import 模块名（包内）
  # """
print("6.6 模块与包示例：")
# 导入内置模块
import math
print("math.pi =", math.pi)
# 别名
import math as m
print("m.sqrt(4) =", m.sqrt(4))
# 导入特定函数
from math import sqrt
print("sqrt(9) =", sqrt(9))

# 6.7 装饰器（扩展知识）
  # """
  # - 定义：修改函数行为的函数（不修改原函数代码）
  # - 结构：
  #   ✅ 装饰器函数：接收函数作为参数，返回包装函数
  #   ✅ @语法糖：@decorator 装饰函数
  # - 应用：
  #   ✅ 日志记录
  #   ✅ 性能计时
  #   ✅ 权限校验
  #   ✅ 缓存
  # - 扩展：
  #   ✅ 带参数装饰器
  #   ✅ 类装饰器
  # """
print("6.7 装饰器示例：")
# 简单装饰器（日志）
def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"调用函数：{func.__name__}")
        result = func(*args, **kwargs)
        print(f"函数{func.__name__}执行完成")
        return result
    return wrapper

@log_decorator
def multiply(a, b):
    return a * b

print("multiply(3, 4) =", multiply(3, 4))

print("\n" + "="*60 + "\n")

# ==================== 第七章：文件和数据结构 ====================
  # """
  # 【核心知识点】
  # 1. 文件操作基础（打开/读取/写入/关闭）
  # 2. 文件模式（r/w/a/r+/w+/a+/b）
  # 3. 上下文管理器（with语句）
  # 4. 结构化数据（JSON/CSV）
  # 5. 数据持久化（pickle）
  # """

print("===== 第七章：文件和数据结构 =====")

# 7.1 文件操作基础（扩展知识）
  # """
  # - 打开：open(filename, mode, encoding)
  #   ✅ filename：文件路径（绝对/相对）
  #   ✅ mode：打开模式（r/w/a等）
  #   ✅ encoding：编码（utf-8/gbk等）
  # - 读取：
  #   ✅ read()：读取全部内容
  #   ✅ readline()：读取一行
  #   ✅ readlines()：读取所有行（列表）
  # - 写入：
  #   ✅ write()：写入字符串
  #   ✅ writelines()：写入字符串列表
  # - 关闭：close()（必须关闭，释放资源）
  # - 扩展：文件指针（seek()/tell()）
  # """
print("7.1 文件操作基础示例：")
# 写入文件
f = open("test.txt", "w", encoding="utf-8")
f.write("Hello File!\n")
f.writelines(["第一行\n", "第二行\n"])
f.close()

# 读取文件
f = open("test.txt", "r", encoding="utf-8")
print("read()：", f.read())
f.close()

# 7.2 文件模式（扩展知识）
  # """
  # - 基础模式：
  #   ✅ r：只读（默认）
  #   ✅ w：写入（覆盖原有内容，无则创建）
  #   ✅ a：追加（末尾写入，无则创建）
  # - 扩展模式：
  #   ✅ r+：读写（不创建）
  #   ✅ w+：读写（覆盖创建）
  #   ✅ a+：读写（追加创建）
  #   ✅ b：二进制模式（rb/wb/ab，用于图片/视频等）
  # - 注意：二进制模式无需指定encoding
  # """
print("7.2 文件模式示例（追加）：")
f = open("test.txt", "a", encoding="utf-8")
f.write("追加内容\n")
f.close()

# 7.3 上下文管理器（扩展知识）
  # """
  # - 定义：with语句（自动关闭文件，即使出错）
  # - 语法：with open(...) as f: 代码块
  # - 优势：
  #   ✅ 无需手动close()
  #   ✅ 异常安全（出错时仍关闭文件）
  # - 扩展：自定义上下文管理器（实现__enter__/__exit__）
  # """
print("7.3 上下文管理器示例：")
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print("with读取：", content)

# 7.4 结构化数据（JSON/CSV）（扩展知识）
  # """
  # - JSON：
  #   ✅ 轻量级数据交换格式
  #   ✅ 模块：json
  #   ✅ 操作：dump()（写入文件）/load()（读取文件）/dumps()（转字符串）/loads()（转对象）
  #   ✅ 注意：JSON仅支持字符串/数字/列表/字典/布尔/None
  # - CSV：
  #   ✅ 逗号分隔值（表格数据）
  #   ✅ 模块：csv
  #   ✅ 操作：reader()/writer()/DictReader()/DictWriter()
  # """
print("7.4 结构化数据示例（JSON）：")
import json
# 写入JSON
data = {"name": "张三", "age": 20}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

# 读取JSON
with open("data.json", "r", encoding="utf-8") as f:
    json_data = json.load(f)
    print("JSON数据：", json_data)

# 7.5 数据持久化（pickle）（扩展知识）
  # """
  # - 定义：Python专用序列化模块（可序列化任意Python对象）
  # - 操作：dump()/load()/dumps()/loads()
  # - 对比JSON：
  #   ✅ 支持更多类型（函数/类/实例等）
  #   ✅ 二进制格式（不可读）
  #   ✅ 仅Python可用（不跨语言）
  # - 注意：安全风险（不要加载不可信的pickle文件）
  # """
print("7.5 数据持久化示例（pickle）：")
import pickle
# 序列化
data_pickle = {"name": "张三", "age": 20}
with open("data.pkl", "wb") as f:
    pickle.dump(data_pickle, f)

# 反序列化
with open("data.pkl", "rb") as f:
    pickle_data = pickle.load(f)
    print("Pickle数据：", pickle_data)

print("\n" + "="*60 + "\n")

# ==================== 第八章：Python的标准库 ====================
  # """
  # 【核心知识点】
  # 1. 常用内置模块
  # 2. 数据处理模块
  # 3. 网络编程模块
  # 4. 并发编程模块
  # 5. 系统交互模块
  # """

print("===== 第八章：Python的标准库 =====")

# 8.1 常用内置模块（扩展知识）
  # """
  # - os：操作系统交互（文件/目录操作）
  #   ✅ os.path：路径处理
  #   ✅ os.listdir()：列出目录文件
  #   ✅ os.mkdir()：创建目录
  # - sys：Python解释器交互
  #   ✅ sys.argv：命令行参数
  #   ✅ sys.path：模块搜索路径
  #   ✅ sys.exit()：退出程序
  # - datetime：日期时间处理
  #   ✅ datetime.datetime：日期时间
  #   ✅ datetime.timedelta：时间差
  #   ✅ 格式化：strftime()/strptime()
  # - random：随机数生成
  #   ✅ random.randint()：整数随机数
  #   ✅ random.choice()：随机选择
  #   ✅ random.shuffle()：打乱列表
  # """
print("8.1 常用内置模块示例：")
# os模块
import os
print("当前目录：", os.getcwd())
print("目录内容：", os.listdir("."))

# datetime模块
from datetime import datetime, timedelta
now = datetime.now()
print("当前时间：", now.strftime("%Y-%m-%d %H:%M:%S"))
tomorrow = now + timedelta(days=1)
print("明天此时：", tomorrow.strftime("%Y-%m-%d %H:%M:%S"))

# random模块
import random
print("随机整数(1-10)：", random.randint(1, 10))
lst_rand = [1, 2, 3, 4, 5]
random.shuffle(lst_rand)
print("打乱列表：", lst_rand)

# 8.2 数据处理模块（扩展知识）
  # """
  # - collections：扩展数据结构
  #   ✅ defaultdict：默认值字典
  #   ✅ Counter：计数
  #   ✅ deque：双端队列（高效增删）
  #   ✅ namedtuple：命名元组
  # - itertools：迭代器工具
  #   ✅ itertools.cycle()：无限循环
  #   ✅ itertools.chain()：连接迭代器
  #   ✅ itertools.product()：笛卡尔积
  # - math：数学函数
  #   ✅ math.pi：圆周率
  #   ✅ math.sqrt()：平方根
  #   ✅ math.sin()/cos()：三角函数
  # """
print("8.2 数据处理模块示例：")
# collections
from collections import defaultdict, Counter
# defaultdict
dd = defaultdict(int)
dd["a"] += 1
print("defaultdict：", dd)
# Counter
cnt = Counter(["a", "b", "a", "c", "a", "b"])
print("Counter：", cnt)

# 8.3 网络编程模块（扩展知识）
  # """
  # - socket：底层网络编程（TCP/UDP）
  # - urllib：URL处理（HTTP请求）
  #   ✅ urllib.request：发送请求
  #   ✅ urllib.parse：解析URL
  # - http：HTTP协议相关
  #   ✅ http.server：简易HTTP服务器
  # - 扩展：Python3.6+推荐使用requests（第三方库）
  # """
print("8.3 网络编程模块示例（urllib）：")
import urllib.request
# 模拟（实际运行需联网）
try:
    response = urllib.request.urlopen("https://www.baidu.com")
    print("HTTP状态码：", response.getcode())
except:
    print("网络请求失败（模拟）")

# 8.4 并发编程模块（扩展知识）
  # """
  # - threading：多线程（IO密集型任务）
  #   ✅ Thread类：创建线程
  #   ✅ Lock：线程锁（避免竞态条件）
  # - multiprocessing：多进程（CPU密集型任务）
  #   ✅ Process类：创建进程
  #   ✅ Pool：进程池
  # - asyncio：异步编程（Python3.4+）
  #   ✅ async/await：异步语法
  #   ✅ EventLoop：事件循环
  # """
print("8.4 并发编程模块示例（threading）：")
import threading
def thread_func(name):
    print(f"线程{name}运行")

# 创建线程
t1 = threading.Thread(target=thread_func, args=("1",))
t2 = threading.Thread(target=thread_func, args=("2",))
# 启动线程
t1.start()
t2.start()
# 等待线程结束
t1.join()
t2.join()

# 8.5 系统交互模块（扩展知识）
  # """
  # - subprocess：执行外部命令
  #   ✅ subprocess.run()：运行命令
  #   ✅ subprocess.Popen()：高级用法
  # - configparser：配置文件处理（INI格式）
  # - logging：日志记录
  #   ✅ 级别：DEBUG/INFO/WARNING/ERROR/CRITICAL
  #   ✅ 处理器：StreamHandler/FileHandler
  # """
print("8.5 系统交互模块示例（logging）：")
import logging
# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.debug("调试信息")
logging.info("普通信息")
logging.warning("警告信息")

print("\n" + "="*60 + "\n")

# ==================== 第九章：第三方库 ====================
  # """
  # 【核心知识点】
  # 1. 包管理工具（pip）
  # 2. 常用第三方库
  # 3. 虚拟环境
  # 4. 库的安装与卸载
  # """

print("===== 第九章：第三方库 =====")

# 9.1 包管理工具（pip）（扩展知识）
  # """
  # - pip：Python官方包管理工具（Python3.4+内置）
  # - 常用命令：
  #   ✅ 安装：pip install 包名 / pip install 包名==版本号
  #   ✅ 升级：pip install --upgrade 包名
  #   ✅ 卸载：pip uninstall 包名
  #   ✅ 列出：pip list / pip freeze（生成requirements.txt）
  #   ✅ 换源：pip install -i https://pypi.tuna.tsinghua.edu.cn/simple 包名
  # - 扩展：
  #   ✅ requirements.txt：记录依赖包（pip install -r requirements.txt）
  #   ✅ pipenv/poetry：高级包管理工具（整合虚拟环境）
  # """
print("9.1 pip常用命令（示例）：")
pip_commands = """
pip install requests          # 安装requests
pip install numpy==1.21.0     # 安装指定版本
pip install --upgrade requests # 升级
pip uninstall requests        # 卸载
pip freeze > requirements.txt # 生成依赖文件
pip install -r requirements.txt # 安装依赖
"""
print(pip_commands)

# 9.2 常用第三方库（扩展知识）
  # """
  # - 数据处理：
  #   ✅ numpy：数值计算（数组）
  #   ✅ pandas：表格数据处理
  #   ✅ matplotlib/seaborn：数据可视化
  # - Web开发：
  #   ✅ requests：HTTP请求（比urllib易用）
  #   ✅ flask/django：Web框架
  #   ✅ fastapi：高性能异步Web框架
  # - 自动化：
  #   ✅ selenium：浏览器自动化
  #   ✅ pyautogui：键鼠自动化
  #   ✅ beautifulsoup4：HTML解析
  # - 人工智能：
  #   ✅ tensorflow/pytorch：深度学习
  #   ✅ scikit-learn：机器学习
  #   ✅ jieba：中文分词
  # """
print("9.2 常用第三方库示例（requests）：")
# 模拟（实际需安装：pip install requests）
try:
    import requests
    response = requests.get("https://www.baidu.com")
    print("requests状态码：", response.status_code)
except ImportError:
    print("请安装requests：pip install requests")

# 9.3 虚拟环境（扩展知识）
  # """
  # - 作用：隔离不同项目的依赖包（避免版本冲突）
  # - 内置venv：
  #   ✅ 创建：python -m venv 环境名
  #   ✅ 激活：
  #     > Windows：环境名\Scripts\activate
  #     > Linux/macOS：source 环境名/bin/activate
  #   ✅ 退出：deactivate
  # - 扩展：
  #   ✅ conda：数据科学常用（支持多语言）
  #   ✅ virtualenv：第三方虚拟环境工具
  # """
print("9.3 虚拟环境常用命令（示例）：")
venv_commands = """
python -m venv myenv          # 创建虚拟环境
# Windows激活
myenv\\Scripts\\activate
# Linux/macOS激活
source myenv/bin/activate
deactivate                   # 退出
"""
print(venv_commands)

print("\n" + "="*60 + "\n")

# ==================== 第十章：面向对象 ====================
  # """
  # 【核心知识点】
  # 1. 类与对象
  # 2. 属性与方法
  # 3. 继承与多态
  # 4. 封装
  # 5. 魔法方法
  # 6. 装饰器与面向对象
  # 7. 设计模式基础
  # """

print("===== 第十章：面向对象 =====")

# 10.1 类与对象（扩展知识）
  # """
  # - 类：对象的模板（属性+方法）
  #   ✅ 定义：class 类名(父类): 代码块
  # - 对象：类的实例（具体的个体）
  #   ✅ 创建：obj = 类名(参数)
  # - 类属性vs实例属性：
  #   ✅ 类属性：类定义的属性（所有实例共享）
  #   ✅ 实例属性：__init__中定义的属性（每个实例独有）
  # - 扩展：
  #   ✅ 动态添加属性：obj.new_attr = value
  #   ✅ 查看属性：dir(obj)/obj.__dict__
  # """
print("10.1 类与对象示例：")
# 定义类
class Person:
    # 类属性
    species = "人类"

    # 构造方法（初始化实例属性）
    def __init__(self, name, age):
        self.name = name  # 实例属性
        self.age = age

# 创建对象
p1 = Person("张三", 20)
p2 = Person("李四", 25)
print("p1：", p1.name, p1.age)
print("p2：", p2.name, p2.age)
print("类属性：", Person.species)

# 10.2 属性与方法（扩展知识）
  # """
  # - 实例方法：第一个参数为self（指向实例）
  # - 类方法：@classmethod，第一个参数为cls（指向类）
  # - 静态方法：@staticmethod，无默认参数
  # - 属性方法：@property，将方法转为属性（无括号调用）
  # - 扩展：
  #   ✅ 私有属性：__attr（实际为_类名__attr，伪私有）
  #   ✅ 私有方法：__method（伪私有）
  # """
print("10.2 属性与方法示例：")
class Student(Person):
    def __init__(self, name, age, score):
        super().__init__(name, age)
        self.score = score

    # 实例方法
    def get_info(self):
        return f"{self.name}，{self.age}岁，分数{self.score}"

    # 类方法
    @classmethod
    def get_species(cls):
        return cls.species

    # 静态方法
    @staticmethod
    def is_adult(age):
        return age >= 18

    # 属性方法
    @property
    def grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        else:
            return "C"

s = Student("王五", 18, 85)
print("实例方法：", s.get_info())
print("类方法：", Student.get_species())
print("静态方法：", Student.is_adult(18))
print("属性方法：", s.grade)  # 无括号调用

# 10.3 继承与多态（扩展知识）
  # """
  # - 继承：子类继承父类的属性和方法
  #   ✅ 单继承：class 子类(父类):
  #   ✅ 多继承：class 子类(父类1, 父类2):（MRO顺序）
  #   ✅ 重写：子类重新定义父类方法
  #   ✅ 扩展：super()调用父类方法
  # - 多态：不同子类对同一方法的不同实现
  #   ✅ 鸭子类型：关注行为而非类型（Python特色）
  # - 扩展：
  #   ✅ MRO：方法解析顺序（子类→父类→祖先类）
  #   ✅ 抽象类：abc模块（强制子类实现方法）
  # """
print("10.3 继承与多态示例：")
# 多态示例
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "汪汪汪"

class Cat(Animal):
    def speak(self):
        return "喵喵喵"

def make_speak(animal):
    print(animal.speak())

make_speak(Dog())
make_speak(Cat())

# 10.4 封装（扩展知识）
  # """
  # - 定义：隐藏内部实现，仅暴露必要接口
  # - 实现：
  #   ✅ 私有属性/方法：__attr/__method
  #   ✅ 属性方法：@property（读）/@attr.setter（写）
  # - 优势：
  #   ✅ 安全性：防止外部随意修改属性
  #   ✅ 可维护性：内部修改不影响外部
  # - 扩展：
  #   ✅ 命名规范：
  #     > _attr：受保护（约定，非强制）
  #     > __attr：私有（名称改写）
  # """
print("10.4 封装示例：")
class Teacher:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # 私有属性

    # 读取私有属性
    @property
    def salary(self):
        return self.__salary

    # 修改私有属性（可控）
    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            raise ValueError("工资必须大于0")

t = Teacher("赵老师", 5000)
print("工资（读取）：", t.salary)
t.salary = 6000
print("工资（修改）：", t.salary)
# t.__salary  # 无法直接访问

# 10.5 魔法方法（扩展知识）
  # """
  # - 定义：以__开头和结尾的特殊方法（自动调用）
  # - 常用魔法方法：
  #   ✅ __init__：构造方法
  #   ✅ __str__：字符串表示（print(obj)）
  #   ✅ __repr__：开发者友好的字符串表示
  #   ✅ __len__：长度（len(obj)）
  #   ✅ __getitem__：索引（obj[key]）
  #   ✅ __call__：对象可调用（obj()）
  # - 扩展：运算符重载（__add__/__sub__等）
  # """
print("10.5 魔法方法示例：")
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"《{self.title}》"

    def __len__(self):
        return self.pages

    def __add__(self, other):
        return self.pages + other.pages

b1 = Book("Python基础", 200)
b2 = Book("Python进阶", 300)
print("__str__：", b1)
print("__len__：", len(b1))
print("__add__：", b1 + b2)

# 10.6 装饰器与面向对象（扩展知识）
  # """
  # - 类装饰器：实现__call__方法的类（装饰函数/类）
  # - 常用装饰器：
  #   ✅ @property：属性方法
  #   ✅ @classmethod：类方法
  #   ✅ @staticmethod：静态方法
  #   ✅ @functools.lru_cache：缓存（类方法/实例方法）
  # - 扩展：
  #   ✅ 装饰器叠加：多个装饰器按顺序应用
  #   ✅ 装饰器参数：嵌套函数实现
  # """
print("10.6 类装饰器示例：")
class TimerDecorator:
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            import time
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"函数{func.__name__}耗时：{end-start:.6f}秒")
            return result
        return wrapper

@TimerDecorator()
def slow_func():
    import time
    time.sleep(0.1)

slow_func()

# 10.7 设计模式基础（扩展知识）
  # """
  # - 单例模式：确保类只有一个实例
  #   ✅ 实现：重写__new__方法
  # - 工厂模式：封装对象创建逻辑
  # - 观察者模式：一对多依赖（一个对象变化通知多个对象）
  # - 扩展：
  #   ✅ 设计模式原则：开闭原则/单一职责/里氏替换等
  #   ✅ 常用库：design_patterns（第三方）
  # """
print("10.7 设计模式示例（单例模式）：")
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print("单例模式：s1 is s2 →", s1 is s2)

print("\n" + "="*60)
print("Python基础语法全攻略已全部加载完成！")
#python的NCRE2级考试基础简单综合应用题
#"""
n = input('请输入一个正整数:')#定义一个变量名{n}，并通过input函数获取用户输入的正整数值
for i in range(eval(n)):#使用for循环和range函数遍历从0到n-1的整数序列#eval函数将字符串类型的输入转换为整数类型
    print('{:0>2}{}'.format(i+1,">"*(i+1)))#在每次循环中，打印格式化的字符串#'{:0>2}{}'表示第一个占位符宽度为2，左侧补0，第二个占位符为任意长度的字符串#i+1表示当前循环的索引加1，">"*(i+1)表示重复">"字符i+1次
#"""
#"""
ns = input("请输入一串数据：")#定义一个变量名{ns}，并通过input函数获取用户输入的一串数据
dnum,dchr = 0,0#初始化两个变量dnum和dchr，分别用于统计数字和字母的个数，初始值为0
for i in ns:#使用for循环遍历输入字符串ns中的每个字符就是第一行用户输入的某某数值
    if i.isnumeric():#判断当前字符是否为数字
        dnum += 1#如果用户输入的是数字那就dnum的值加1
    elif i.isalpha():#判断当前字符是否为字母
        dchr += 1#如果用户输入的是字母那就dchr的值加1
    else:#其他字符不做处理
        pass#其他字符不做处理，pass语句表示占位符
print('数字个数：{}，字母个数：{}'.format(dnum,dchr))#打印统计结果，显示数字和字母的个数#使用format方法将dnum和dchr的值插入到字符串中
#"""
#"""
std = [['张三',90,87,95],['李四',83,80,87],['王五',73,57,55]]#这一行的意思是：定义一个std的二位数组，他的元素里面包括的各个人的成绩
modl = "亲爱的{}, 你的考试成绩是: 英语{}, 数学{}, Python语言{}, 总成绩{}.特此通知."#定义一个modl的字符串变量，用于存储格式化的通知模板

for st in std:#使用for循环遍历std数组中的每个学生成绩列表
    cnt = 0#初始化一个变量cnt，用于存储每个学生的总成绩，初始值为0
    for i in range(3):#使用for循环遍历前三个成绩的索引（0、1、2）
        cnt += st[i+1]#将每个成绩累加到cnt变量中#st[i+1]表示获取学生成绩列表中的第i+1个元素（即成绩）
    print(modl.format(st[0],st[1],st[2],st[3],cnt))#使用modl模板和format方法打印每个学生的成绩通知#st[0]表示学生姓名，st[1]、st[2]、st[3]分别表示英语、数学和Python语言成绩，cnt表示总成绩
#"""
#"""
import turtle as t#import导入一个叫做turtle的模块并且重新给它定义名为t
for i in range(3):#又for的循环语句循环3次；这一行的索引的数值是0、1、2;应为我要在画布上面画等腰三角形三次循环是必然
    t.seth(i*120)#设置箭头的朝向角度为i乘以120度；这一行的意思是：第一次循环的时候箭头朝向0度，第二次循环的时候箭头朝向120度，第三次循环的时候箭头朝向240度
    t.fd(200)#让箭头向前走200个像素；这一行的意思是：让箭头从画布的中心点向前走200个像素
#"""
#"""
# data = input()  # 课程名 考分
# sum = 0
# num = 0
# hight_score = 0
# hight_course = ""
# low_score = 0
# low_course = ""
# while data:
#     num +=1
#     ls = data.split(" ")
#     score = int(ls[1])
#     sum += score
#     if num == 1:
#         hight_score = score
#         low_score = score
#         low_course = ls[0]
#         hight_course = ls[0]
#     else:
#         if score > hight_score:
#             hight_score = score
#             hight_course = ls[0]
#         if score < low_score:
#             low_score = score
#             low_course = ls[0]
#     data = input()
# avg = sum/num
# print("最高分课程是{} {}, 最低分课程是{} {}, 平均分是{:.2f}".format(hight_course,hight_score,low_course,low_score,avg))
#"""
#"""
xz = input("请输入星座中文名称（例如，双子座）：")
file = open("PY301-SunSign.csv","r")
text = file.read()
ls = []
for item in text.split("\n"):
    
    temp = item.split(",")
    
    if temp[1] == xz:
        print("{}的生日位于{}-{}之间".format(temp[1],temp[2],temp[3]))
        break

file.close()
#"""
#///
file = open("PY301-SunSign.csv","r")
text = file.read()
ls = []
xzs = {}
for item in text.split("\n")[1:-1]:
    temp = item.split(",")
    ls.append(temp)
while True:
    shuru = input("请输入星座序号（例如，5）")
    ids = shuru.split(" ")
    for id in ids:
        temp = ls[int(id)-1]
        fd = temp[2][-2:]
        fm = temp[2][:-2]
        sd = temp[3][-2:]
        sm = temp[3][:-2]
        print("{}({})的生日是{}月{}日至{}月{}日之间".format(temp[1],temp[4],fm,fd,sm,sd))
#///
#///
file = open("PY301-SunSign.csv","r")
text = file.read()
ls = []
xzs = {}
for item in text.split("\n")[1:-1]:
      temp = item.split(",")
      ls.append(temp)
while True:
      shuru = input("请输入星座序号（例如，5）")
      ids = shuru.split(" ")
      
      for id in ids:
            flag = False
            if id.isnumeric() and 1<= int(id) and int(id) <= 12:
                  flag = True
            if flag:
                  temp = ls[int(id)-1]
                  fd = temp[2][-2:]
                  fm = temp[2][:-2]
                  sd = temp[3][-2:]
                  sm = temp[3][:-2]
                  print("{}({})的生日是{}月{}日至{}月{}日之间".format(temp[1],temp[4],fm,fd,sm,sd))
            if flag == False:
                  print("输入星座序号有误！")
#///
#///
def wake_up(request, mac='DC-4A-3E-78-3E-0A'):
    MAC = mac
    BROADCAST = "192.168.0.255"
    if len(MAC) != 17:
        raise ValueError("MAC address should be set as form 'XX-XX-XX-XX-XX-XX'")
    mac_address = MAC.replace("-", '')
    data = ''.join(['FFFFFFFFFFFF', mac_address * 20])  # 构造原始数据格式
    send_data = b''

    # 把原始数据转换为16进制字节数组，
    for i in range(0, len(data), 2):
        send_data = b''.join([send_data, struct.pack('B', int(data[i: i + 2], 16))])
    print(send_data)

    # 通过socket广播出去，为避免失败，间隔广播三次
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.sendto(send_data, (BROADCAST, 7))
        time.sleep(1)
        sock.sendto(send_data, (BROADCAST, 7))
        time.sleep(1)
        sock.sendto(send_data, (BROADCAST, 7))
        return HttpResponse()
        print("Done")
    except Exception as e:
        return HttpResponse()
        print(e)
#///