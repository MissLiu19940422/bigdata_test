# -*- coding: utf-8 -*-
# coding=utf-8
# coding: utf-8
# 上述三句都表示声明编码格式   gbk gbk2312

#seek(offset[,whence])	设置文件读取位置
# offset	偏移量
# whence	0表示从文件开头开始偏移，1表示从当前位置开始偏移，2表示从文件末尾开始偏移



file = open('score.txt', 'r', encoding='utf-8')
file.seek(7, 0)          # 从开头处偏移7个字节  ，一般空格、\n，,都只占一个字节
result = file.read(9)   # 从当前读写位置读取数据,read()#默认值是-1，一般默认值都是可以省略，表示读取文件中所有的数据
#read(size):表示你要从文件开头读取的字符数或者字节数的大小

#Python中的调试模式，print（）

print(result)
file.close()
#文件与目录管理 
#新建文件
#文件的创建，文件不存在，则创建，文件存在，则覆盖
# file = open('test.txt', 'w', encoding='utf-8')
import os #模块.函数名
# from os  import path #函数名
#文件的删除
#存在。直接删除,不存在，则程序报错
# os.remove('test.txt')
#重命名文件，
# os.rename("text.txt", "study.txt")
#文件的关闭，file对象.close()
#创建目录，如果目录存在，则程序报错，mkdir
# os.mkdir('test')
#删除目录， 如果目录不存在，则程序报错，rmdir
# os.rmdir('test')
result = os.getcwd()
print(result)




