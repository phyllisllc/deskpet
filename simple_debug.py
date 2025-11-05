#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单调试脚本 - 只测试PetWidget初始化
"""

import sys
import os

# 确保Python能找到当前目录的模块
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    print("开始测试PetWidget初始化...")
    
    # 导入必要的模块
    from PyQt5.QtWidgets import QApplication, QLabel
    from PyQt5.QtCore import Qt
    
    # 创建QApplication实例
    app = QApplication([])
    
    # 尝试导入并初始化PetWidget
    print("导入PetWidget类...")
    from pet_template import PetWidget
    
    print("创建PetWidget实例...")
    widget = PetWidget()
    print("PetWidget初始化成功!")
    
    # 测试设置宠物状态
    print("设置宠物状态为front...")
    widget.set_pet_state("front")
    print("宠物状态设置成功!")
    
    print("\n所有测试都通过了!")
    
    # 不启动事件循环，直接退出
    sys.exit(0)
    
except Exception as e:
    print(f"发生错误: {type(e).__name__}: {e}")
    import traceback
    print("\n详细错误信息:")
    traceback.print_exc()
    sys.exit(1)