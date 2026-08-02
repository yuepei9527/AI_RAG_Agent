#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/1 20:43
@Author : yuepei@126.com
@File   : 01测试APIKEY的使用.py
"""
import os
from openai import OpenAI

client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下面替换为：api_key="sk-xxx",
    api_key="dummy_key", # 本地可以随便写，但不能删掉
    base_url="http://localhost:11434/v1", # ollama要启动
)
completion = client.chat.completions.create(
    model="qwen2.5:0.5b-instruct", # ollama要启动，并且有相应模型
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你是谁？"},
    ],
    stream=True,
)
for chunk in completion:
    print(chunk.choices[0].delta.content, end="", flush=True)