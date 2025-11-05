#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版桌面宠物测试程序
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class SimplePet(QWidget):
    def __init__(self):
        super().__init__()
        print("正在初始化桌面宠物...")
        
        # 设置窗口属性
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # 创建简单的文字标签
        self.label = QLabel("🐱", self)
        self.label.setFont(QFont("SimHei", 48))
        
        # 调整窗口大小
        self.resize(100, 100)
        self.label.resize(100, 100)
        self.label.setAlignment(Qt.AlignCenter)
        
        # 移动到屏幕中心
        self.move_to_center()
        
        print("桌面宠物初始化完成，显示在屏幕上")
        self.show()
    
    def move_to_center(self):
        """移动窗口到屏幕中心"""
        screen = QApplication.desktop().screenGeometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def mousePressEvent(self, event):
        """鼠标按下事件"""
        self.oldPos = event.globalPos()
    
    def mouseMoveEvent(self, event):
        """鼠标移动事件"""
        delta = QPoint(event.globalPos() - self.oldPos)
        self.move(self.x() + delta.x(), self.y() + delta.y())
        self.oldPos = event.globalPos()

if __name__ == "__main__":
    print("启动桌面宠物程序...")
    app = QApplication(sys.argv)
    print("PyQt5应用程序创建成功")
    pet = SimplePet()
    print("桌面宠物已创建，程序运行中...")
    sys.exit(app.exec_())