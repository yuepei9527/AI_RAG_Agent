#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/2 23:08
@Author : yuepei@126.com
@File   : 07LangChain访问阿里云嵌入模型.py
"""
from langchain_community.embeddings import DashScopeEmbeddings

# 创建模型对象，不传model默认用的是text-embeddings-V1
model = DashScopeEmbeddings()

# 不用invoke stream
# embed_query/embed_documents
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你","我稀饭你","晚上吃啥"]))