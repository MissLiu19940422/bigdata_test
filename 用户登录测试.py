info  = {} #创建一个空字典，用来存放用户账号和密码
先定义一个登录函数
def denglu():
    while True:
        username = input("请输入用户名：")
        pwd = input("请输入密码：")
        if username not in list(info.keys()):
            print("用户不存在,请先注册")
            register()#后续补充注册的函数
        else:
            if pwd == info[username]:
                print("登录成功")
                break
            else:
                print("密码错误，请重新输入密码！")
def register():
    user = input("请输入要注册的用户名：")
    pwd =input("请输入你的密码")
    info[user] = pwd
    print("注册成功")

def main():
    while True:
        flag = input("你是否有账号（Y/N）")
        if flag == "Y":
            denglu()
        elif flag == "N":
            register()
        else:
            print("输入错误，请重新输入！")

if __name__ == "__main__":
    main()
# info = {"ADMIN": "123456"}
# print(info.keys())
1、如果注册成功了之后，跳转到登录；
2、注册的时候建议确认密码：
3.建议采用文件存储账密
4.自由发挥

demo：最小可运行的单元