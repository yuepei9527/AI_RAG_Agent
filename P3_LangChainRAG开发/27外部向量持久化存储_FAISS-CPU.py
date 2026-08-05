#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/4 14:36
@Author : yuepei@126.com
@File   : 27外部向量持久化存储.py
"""
#pip install faiss-cpu langchain langchain-community dashscope
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import DashScopeEmbeddings

embedding = DashScopeEmbeddings()

# # 先写入示例文本，构建向量库
# texts = [
#     "Python语法简单，上手门槛低",
#     "C++性能高，学习难度大",
#     "大模型RAG用来做知识库问答"
# ]
#
# # 新建向量库
# db = FAISS.from_texts(texts, embedding=embedding)
#
# # 持久化保存到本地磁盘
# db.save_local("./faiss_index")

db = FAISS.load_local("./faiss_index", embeddings=embedding, allow_dangerous_deserialization=True)

# 检索
res = db.similarity_search("Python是不是简单易学呀", k=2)
for doc in res:
    print(doc.page_content)