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
