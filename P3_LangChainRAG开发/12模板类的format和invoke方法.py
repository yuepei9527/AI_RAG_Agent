#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/3 10:21
@Author : yuepei@126.com
@File   : 12模板类的format和invoke方法.py
"""
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import FewShotPromptTemplate
from langchain_core.prompts import ChatPromptTemplate

"""
PromptTemplate -> StringPromptTemplate -> BasePromptTemplate -> Runnableserializable -> Runnable
FewShotPromptTemplate -> StringPromptTemplate -> BasePromptTemplate -> Runnableserializable -> Runnable
ChatPromptTemplate -> BasechatPromptTemplate -> BasePromptTemplate -> Runnableserializable -> Runnable
"""

template = PromptTemplate.from_template("我的邻居是:{lastname}, 最喜欢:{hobby}")

res = template.format(lastname="张大明", hobby="钓鱼")
print(res, type(res))

res2 = template.invoke({"lastname":"周杰轮","hobby":"唱歌"})
print(res2, type(res2))
