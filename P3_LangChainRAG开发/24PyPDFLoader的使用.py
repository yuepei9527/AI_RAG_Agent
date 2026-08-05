#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/4 12:39
@Author : yuepei@126.com
@File   : 24PyPDFLoader的使用.py
"""
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="./data/OpenCV-Python中文教程.pdf",
    mode="page", # 默认是page模式，每个页面形成一个Document文档对象，
                 # single模式，不管有多少页，只返回1个Document对象
    #password = "" # pdf文档有密码才需要
)

i = 0
for doc in loader.lazy_load():
    i += 1
    print(doc)
    print("="*20, i)