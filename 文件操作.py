#打开（这个文件存不存在）
#操作（读写操作，包含查看和写入）
#关闭（这个文件存不存在）
#文件打开的方式有两种，第一种，open（）  with open() 
#  f = open(路径，模式，编码）
# f = open("text.txt")
#r/rb：只读模式 字节流:二进制文件，图片、音频、视频
#w/wb：只写模式
#a/ab：追加模式
#r+/rb+：读写模式read+write

#文件打开
# f = open('text.txt','r',encoding='utf-8')
# #读取文件内容，1、全部读，read（）  2、只读一行，readline() 3、一行一行读，readlines()
# # print(f.read())
# # print(f.readline())
# # print(f.readline())
# print(f.readlines())

# #文件关闭
# f.close()

# #with open（）
# with open('text.txt','r',encoding='utf-8') as f:
#     print(f.read())

# #如果读取一个不存在的文件，会怎么样？
# f = open('text1.txt','r',encoding='utf-8')
# print(f.read())  #会报错，文件不存在


#自己倒腾写的文件
# f = open("test.txt",'w',encoding='utf-8')
# # print(f.write("hello world"))
# print(f.write("hello worldxxxx"))
#a
f = open("test.txt",'a',encoding='utf-8')
# print(f.write("hello world"))
print(f.write("\nhello world"))

     