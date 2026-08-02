#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/2 17:31
@Author : yuepei@126.com
@File   : 03LangChain访问Ollama本地模型.py
"""
# langchain_ollama
from langchain_ollama import OllamaLLM

model = OllamaLLM(model="qwen2.5:0.5b-instruct")

res = model.invoke(input="你是谁呀能做什么？")

print(res)