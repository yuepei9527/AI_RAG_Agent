#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/1 20:43
@Author : yuepei@126.com
@File   : 01测试APIKEY的使用.py
https://www.bilibili.com/video/BV1yjz5BLEoY?spm_id_from=333.788.videopod.episodes&vd_source=bdf1567680c44f72b0a1fff4ad90e553&p=8
"""
import os
from openai import OpenAI

client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下面替换为：api_key="sk-xxx",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
completion = client.chat.completions.create(
    model="deepseek-v3",#qwen3-max",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你是谁？"},
    ],
    stream=True,
)
for chunk in completion:
    print(chunk.choices[0].delta.content, end="", flush=True)