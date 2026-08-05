#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/3 12:42
@Author : yuepei@126.com
@File   : 17StrOutputParser解析器.py
"""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models. tongyi import ChatTongyi
from langchain_core.runnables import RunnableLambda

parser = StrOutputParser()

model = ChatTongyi(model="qwen3-max")

first_prompt = PromptTemplate.from_template(
    "我邻居姓:{lastname}，刚生了{gender}，请起名，仅告知我名字无需其它内容。"
)

second_prompt = PromptTemplate.from_template(
    "姓名:{name}，请帮我解析含义。"
)

# 函数的入参：AIMessage -> dict ({"name": "xxx"})
my_func = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})

#chain = first_prompt | model | my_func | second_prompt | model | parser
#直接使用函数，不使用RunnableLambda也可以，底层会自动转换
chain = first_prompt | model | (lambda ai_msg: {"name": ai_msg.content}) | second_prompt | model | parser

for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk, end="", flush=True)
