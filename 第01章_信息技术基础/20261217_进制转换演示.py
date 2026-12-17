# -*- coding: utf-8 -*-
"""第01章 信息技术基础 · 进制转换演示
作者：原峰山 . 2026-12-17
配套「大学信息技术与人工智能基础」课程
"""

def show_conversion(n):
    """打印一个十进制数的二进制、八进制、十六进制表示"""
    print(f"十进制 {n}  ->  二进制 {bin(n)}")
    print(f"十进制 {n}  ->  八进制 {oct(n)}")
    print(f"十进制 {n}  ->  十六进制 {hex(n)}")

if __name__ == "__main__":
    for number in [10, 255, 2026]:
        show_conversion(number)
        print("-" * 30)
