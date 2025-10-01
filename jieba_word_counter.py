"""
jieba_word_counter.py
中文文本分词与词频统计工具
"""
import jieba
import pandas as pd


class WordCut():

    def __init__(self):
        self.word_cut = []
        self.word_frequency = {}
        self.custom_word = None
        self.stop_words_set = set()

    # 加载需要统计的文本，支持str、list、dataframe格式
    def load_data(self,data,custom_word):
        if custom_word:
            self.custom_word = custom_word
            jieba.load_userdict(custom_word)

        if isinstance(data, str):
            self.word_cut = jieba.lcut(data)
        elif isinstance(data, list):
            self.word_cut = jieba.lcut("".join(data))
        elif isinstance(data, pd.Series):
            self.word_cut = jieba.lcut("".join([str(w).replace("\n","") for w in data.values]))
        else:
            print("TypeError:only str or list or pd.Series")

        return self.word_cut

    # 自定义停用词表，删除停用词
    def delete_stopwords(self,stopwords_path="./dataset/stopword.txt"):
        with open(stopwords_path,'r',encoding='utf-8') as f:
            self.stop_words_set = set([line.rstrip("\n") for line in f.readlines()])

        self.word_cut = [word for word in self.word_cut if not word in self.stop_words_set]

        return self.word_cut

    # 统计词频，并输出降序字典
    def count_words(self):
        self.word_frequency = {}
        for word in self.word_cut:
            self.word_frequency[word] = self.word_frequency.get(word,0) + 1

        return dict(sorted(self.word_frequency.items(), key=lambda x: x[1], reverse=True))


