#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/3 21:55
@Author : yuepei@126.com
@File   : 23JSONLoader的使用.py
"""
from langchain_community.document_loaders import JSONLoader
from prompt_toolkit import document

loader = JSONLoader(
    file_path="./data/stu.json",
    jq_schema=".other.addr"
)

document = loader.load()
print(document)

loader1 = JSONLoader(
    file_path="./data/stus.json",
    jq_schema=".[].name"
)

document = loader1.load()
print(document)

loader2 = JSONLoader(
    file_path="./data/stu_json_lines.json",
    jq_schema=".name",
    json_lines=True
)

document = loader2.load()
print(document)