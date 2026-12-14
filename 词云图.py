import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 1. 准本的文本数据存在在当前文件夹下的text.txt 文件中
with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()
# 2. 定义停用词集合 (过滤无意义的词)
stopwords = {'的', '是', '和', '也', '在', '一个', '可以', '对', '等', '会', '不', '但', '那样', '未来', '带来'}

# 3. 中文分词处理
# 使用 jieba 进行分词，返回一个生成器，转换为列表
words = jieba.cut(text)
# 过滤停用词，并将长度大于1的词保留（单字在中文词云中通常意义不大）
filtered_words = [word for word in words if word not in stopwords and len(word) > 1]

# 将过滤后的词列表用空格拼接成字符串 (wordcloud 默认以空格分割词语)
processed_text = " ".join(filtered_words)

# 4. 生成词云
# 注意：生成中文词云必须指定中文字体路径，否则会显示为方块乱码
# Windows 系统通常使用 'simhei.ttf' (黑体) 或 'msyh.ttc' (微软雅黑)
# Mac 系统通常使用 '/System/Library/Fonts/PingFang.ttc' (苹方)
font_path_str = r"C:\Windows\Fonts\微软雅黑\msyh.ttc"
 # 请根据你的操作系统修改此路径

wordcloud = WordCloud(
    font_path=font_path_str,        # 指定中文字体
    background_color="white",       # 背景颜色设置为白色
    width=800,                      # 图片宽度
    height=600,                     # 图片高度
    max_words=100,                  # 最多显示词数
    max_font_size=100,              # 最大字体大小
    random_state=42                 # 随机种子，保证每次生成的颜色分布一致
).generate(processed_text)          # 传入处理好的文本字符串

# 5. 使用 matplotlib 显示和保存词云图
plt.figure(figsize=(10, 8), dpi=100)
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")  # 隐藏坐标轴
plt.title("人工智能文本词云图", fontproperties="SimHei", fontsize=20) # 设置标题并指定字体

# 显示图片
plt.show()

# 将词云图保存到本地文件
wordcloud.to_file("wordcloud_output.png")
print("词云图已生成并保存为 wordcloud_output.png")

