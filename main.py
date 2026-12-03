# -*- coding: utf-8 -*-
from __future__ import print_function
import sys

def greet(name):
    return "Hello, %s!" % name

def add(a, b):
    return a + b

def main():
    name = "GitHub"
    if len(sys.argv) > 1:
        name = sys.argv[1]
    print(greet(name))
    print("2 + 3 = %d" % add(2, 3))

if __name__ == "__main__":
    main()

# 新增的平方计算演示
def demo_square():
    x = 4
    print("%d 的平方是 %d" % (x, x * x))
# 这是一个新的上传测试
print("【验证成功】这是我在虚拟机本地新增的代码！")
print("【最终演示 V3.0】这是我在虚拟机成功上传的代码！")
print("【演示V4】，这是我新加的内容！第四个新增内容！！")
print("【演示V5】，这是我新加的内11111111容！第五个新增内容")
print("【演示V666】，这是我新加的内容！第五个新增内容")
