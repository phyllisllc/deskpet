#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最小化的PetWidget测试脚本
"""

import sys
import os

def test_minimal_widget():
    """测试最小化的PetWidget实现"""
    try:
        # 导入必要的模块
        print("导入PyQt5...")
        from PyQt5.QtWidgets import QApplication, QLabel
        from PyQt5.QtCore import Qt
        
        # 创建QApplication
        app = QApplication([])
        
        # 创建一个简单的标签作为宠物
        print("创建简单标签...")
        label = QLabel("🐱")
        label.setWindowFlags(Qt.Window | Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        label.setAttribute(Qt.WA_TranslucentBackground)
        label.setStyleSheet("font-size: 40px;")
        label.show()
        
        print("简单窗口显示成功!")
        print("按Ctrl+C退出测试")
        
        # 运行事件循环
        sys.exit(app.exec_())
        
    except Exception as e:
        print(f"测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_minimal_widget()