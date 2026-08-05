#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Time   : 2026/8/3 11:03
@Author : yuepei@126.com
@File   : 15[扩展]Python的或运算符的重写.py
"""
class Test(object):
    def __init__(self, name):
        self.name = name

    def __or__(self, other):
        return MySequence(self, other)

    def __str__(self):
        return self.name

class MySequence(object):
    def __init__(self, *args):
        self.sequence = []
        for arg in args:
            self.sequence.append(arg)

    def __or__(self, other):
        self.sequence.append(other)
        return self

    def run(self):
        for i in self.sequence:
            print(i)

if __name__ == "__main__":
    a = Test("a")
    b = Test("b")
    c = Test("c")
    d = Test("d")
    e = Test("e")

    f = a | b | c | d | e
    f.run()
    print(type(f))