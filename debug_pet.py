#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试脚本 - 逐步测试pet_template.py的各个组件
"""

import sys
import os

def test_imports():
    """测试所有导入是否正常"""
    print("测试导入...")
    try:
        # 测试PyQt5导入
        print("测试PyQt5导入...")
        from PyQt5.QtWidgets import QApplication, QWidget, QLabel
        from PyQt5.QtGui import QPixmap
        from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
        print("PyQt5导入成功!")
        
        # 测试自定义模块导入
        print("测试自定义模块导入...")
        from reminder_system import ReminderSystem
        from pet_customization import PetCustomizationDialog
        print("自定义模块导入成功!")
        
        return True
    except Exception as e:
        print(f"导入失败: {e}")
        return False

def main():
    """主调试函数"""
    print("开始调试桌面宠物应用...")
    
    # 1. 测试导入
    if not test_imports():
        print("导入测试失败，程序无法继续运行")
        return
    
    print("\n导入测试通过!")
    
    # 2. 测试配置文件访问
    print("\n测试配置文件访问...")
    try:
        config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pet_config.json")
        print(f"配置文件路径: {config_path}")
        if os.path.exists(config_path):
            print(f"配置文件存在，大小: {os.path.getsize(config_path)} bytes")
        else:
            print("配置文件不存在，这是正常的，首次运行会创建")
    except Exception as e:
        print(f"配置文件访问失败: {e}")
    
    # 3. 测试图片目录
    print("\n测试图片目录...")
    try:
        image_dir = "image"
        if not os.path.exists(image_dir):
            os.makedirs(image_dir)
            print(f"创建图片目录: {image_dir}")
        else:
            print(f"图片目录已存在: {image_dir}")
    except Exception as e:
        print(f"图片目录访问失败: {e}")
    
    print("\n基本测试完成! 请检查上述输出以查找可能的问题")
    
if __name__ == "__main__":
    main()