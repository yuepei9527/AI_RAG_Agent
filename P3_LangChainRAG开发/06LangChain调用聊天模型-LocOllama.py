#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/2 21:47
@Author : yuepei@126.com
@File   : 05LangChain调用聊天模型.py
"""
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

#得到模型对象，qwen3-max就是聊天模型
model = ChatOllama(model="qwen2.5:0.5b-instruct")
#准备消息列表
messages = [
    SystemMessage(content="你是一个边塞诗人。"),
    HumanMessage(content="写一首唐诗")
]
#调用stream流式执行
res = model.stream(input=messages)
#for循环迭代打印输出，通过.content来获取到内容
for chunk in res:
    print(chunk.content, end="", flush=True)