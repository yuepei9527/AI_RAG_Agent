#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/4 14:36
@Author : yuepei@126.com
@File   : 27外部向量持久化存储.py
"""
import chromadb
#在我当前的环境下（），运行报错了

from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader, PyPDFLoader
from openai import http_client
from tornado.locale import CSVLocale
from langchain_core.embeddings import FakeEmbeddings

import os
os.environ["CHROMA_TELEMETRY"] = "False"
# Chroma 向量数据库（轻量级）
# 确保langchain-chroma chromadb这两个库安装了的，没有的话请pip install

http_client = chromadb.HttpClient(
    host="127.0.0.1",
    port=8002,
)

vector_store = Chroma(
    collection_name="test", # 当前向量存储起个名字，类似数据库的表名称
    embedding_function=DashScopeEmbeddings(),#FakeEmbeddings(size=1536), # 嵌入模型
    #persist_directory="./chroma_db",  # 指定数据存放的文件夹
    client=http_client,
)

# loader = CSVLoader(
#     file_path="./data/info.csv",
#     encoding="utf-8",
#     source_column="source",  # 指定本条数据的来源是哪里
# )
#
# documents = loader.load()
# # id1 id2 id3 id4 ...
# # 向量存储的 新增/删除/检索
# vector_store.add_documents(
#     documents=documents, # 被添加的文档，类型：list[Document]
#     ids=["id"+str(i) for i in range(1, len(documents)+1)], # 给添加的文档提供id（字符串） list[str]
# )
#
# # 删除 传入[id, id...]
# vector_store.delete(["id1", "id2"])

# 检索 返回类型list[Document]
result = vector_store.similarity_search(
    "Python是不是简单易学呀",
    3
)

print(result)