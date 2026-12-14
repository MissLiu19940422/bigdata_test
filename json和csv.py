# json格式样例   最外层是一个字典，由字典和列表嵌套组成
{
    "name": "张三",
    "age": 18,
    "hobby": ["football", "basketball"],
    "is_married": False,
    "address": {
        "city": "上海",
        "street": "上海路"
    }

}


# csv格式样例
# name,age,hobby,is_married,address
# 张三,18,football,basketball,上海,上海路

# # CSV模块
# import csv  #导入csv模块

# with open('score.csv', 'w', encoding='utf-8') as f:  #打开文件，如果文件不存在，则创建文件
#     writer = csv.writer(f)  #打开了一个csv文件，可以在文件中写入
# print(writer)

# reader()方法
#   接收一个可迭代对象，返回一个迭代器对象，迭代器对象返回的是元组，元组中的元素是CSV文件中的每一列数据，每一行为列表。（打开了的csv文件）
#   参数：
#       file：文件对象
#       delimiter：分隔符，默认是逗号
#       quotechar：引号，默认是双引号
#       quoting：引号类型，默认是csv.QUOTE_MINIMAL

# writer()方法
#   接收一个可迭代对象，返回一个迭代器对象，迭代器对象返回的是元组，元组中的元素是CSV文件中的每一列数据。
#   参数：
#       file：文件对象
#       delimiter：分隔符，默认是逗号
#       quotechar：引号，默认是双引号
#       quoting：引号类型，默认是csv.QUOTE_MINIMAL
#       lineterminator：换行符，默认是\n

# writerow()方法按行写入内容,接收一个列表作为参数，写入时会将元素按逗号分隔.
# writerows()方法按行写入内容，接收一个列表作为参数，列表中的元素是列表，写入时会将元素按逗号分隔.

#读取score.txt中的数据放到score.csv
import csv

with open("score.csv", "r+", encoding="utf-8") as f:
    writer1= csv.writer(f)  #writer1作为一个csv的文件对象，相当于我把这个文件打开之后放在writer1这个变量中
    with open("score.txt", "r", encoding="utf-8") as f1:  #也是一样，读取score.txt中数据
        # print(f1.readlines())
        for line in f1.readlines():  #f1.readlines()方法读取score.txt中的数据
            line_list = line.strip('\n').split(' ')  #将score.txt中的数据按空格分割，并去掉换行符
            writer1.writerow(line_list)  #将分割后的数据写入score.csv中


# with open("score.txt", "r", encoding="utf-8") as f1:  #也是一样，读取score.txt中数据
#        for line in f1.readlines():  #f1.readlines()方法读取score.txt中的数据
#             line_list = line.strip('\n').split(' ')  #将score.txt中的数据按空格分割，并去掉换行符
#             print(line_list)

   

with open('score.csv', 'r+', encoding='utf-8') as f:
    writer = csv.writer(f)
    with open('score.txt', 'r', encoding='utf-8') as f1:
        for line in f1.readlines():
            line_list = line.strip('\n').split(' ')
            writer.writerow(line_list)
#json模块的主要方法有：
#   dumps()方法：将python对象转换成json字符串
#   loads()方法：将json字符串转换成python对象
#   dump()方法：将python对象转换成json字符串，并写入文件
#   load()方法：将json字符串转换成python对象，并读取文件

#json.loads()方法：将json字符串转换成python对象
#json.dumps()方法：将python对象转换成json字符串
#json.dump()方法：将python对象转换成json字符串，并写入文件
#json.load()方法：将json字符串转换成python对象，并读取文件
#使用json模块操作json文件
