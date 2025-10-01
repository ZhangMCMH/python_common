# 中文文本分词与词频统计工具

一个基于 jieba 的中文文本分析工具，支持分词、停用词过滤和词频统计。

## 功能特性
- 支持多种数据输入格式（字符串、列表、Pandas Series）
- 自定义词典支持
- 停用词过滤
- 自动词频统计与排序

## 安装依赖
```bash
pip install jieba pandas
```

## 快速开始
```python
from text_analyzer import WordCut

# 初始化分析器
analyzer = WordCut()

# 加载文本数据
analyzer.load_data("你的中文文本", custom_word=None)

# 过滤停用词
analyzer.delete_stopwords("stopwords.txt")

# 获取词频统计
word_freq = analyzer.count_words()
print(word_freq)
```

## 输入格式支持
- 字符串：`"这是一个测试文本"`
- 列表：`["文本1", "文本2", "文本3"]`
- Pandas Series：`pd.Series(["数据1", "数据2"])