#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
桌面宠物应用程序 - 修复版本
基于PyQt5实现的可拖拽宠物组件
"""

import sys
import os
import json

# 导入PyQt5模块
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMenu, QAction, QFileDialog
from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QCursor, QPixmap, QPainter

# 配置文件路径
CONFIG_FILE = "pet_config.json"
class PetWidget(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.initUI()
        self.initDrag()
        self.initContextMenu()
        self.initAnimation()
        self.load_user_config()
    
    def initUI(self):
        """初始化用户界面"""
        self.setText("🐱")
        self.setWindowFlags(Qt.Window | Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("font-size: 40px;")
        self.resize(100, 100)
        self.move(100, 100)
        self.setAlignment(Qt.AlignCenter)
        
    def initDrag(self):
        """初始化拖拽功能"""
        self.is_dragging = False
        self.drag_position = QPoint()
    
    def initContextMenu(self):
        """初始化右键菜单"""
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self.showContextMenu)
    
    def initAnimation(self):
        """初始化动画功能"""
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
    
    def mousePressEvent(self, event):
        """鼠标按下事件"""
        if event.button() == Qt.LeftButton:
            self.is_dragging = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """鼠标移动事件"""
        if self.is_dragging and event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
    
    def mouseReleaseEvent(self, event):
        """鼠标释放事件"""
        if event.button() == Qt.LeftButton:
            self.is_dragging = False
    
    def showContextMenu(self, position):
        """显示右键菜单"""
        menu = QMenu(self)
        
        # 设置宠物状态的菜单项
        front_action = QAction("正面", self)
        front_action.triggered.connect(lambda: self.set_pet_state("front"))
        
        up_action = QAction("开心", self)
        up_action.triggered.connect(lambda: self.set_pet_state("up"))
        
        # 自定义宠物
        customize_action = QAction("自定义宠物", self)
        customize_action.triggered.connect(self.customize_pet)
        
        # 退出程序
        exit_action = QAction("退出", self)
        exit_action.triggered.connect(QApplication.instance().quit)
        
        menu.addAction(front_action)
        menu.addAction(up_action)
        menu.addSeparator()
        menu.addAction(customize_action)
        menu.addSeparator()
        menu.addAction(exit_action)
        
        menu.exec_(self.mapToGlobal(position))
    
    def set_pet_state(self, state):
        """设置宠物状态"""
        # 读取配置文件获取选中的样式
        selected_style = "cat"  # 默认样式
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    selected_style = config.get('selected_style', 'cat')
        except Exception as e:
            print(f"读取配置文件失败: {e}")
        
        # 根据不同样式设置不同的emoji
        if selected_style == "dog":
            if state == "front":
                self.setText("🐶")
                self.setStyleSheet("font-size: 40px; color: brown;")
            elif state == "up":
                self.setText("🐕")
                self.setStyleSheet("font-size: 40px; color: brown;")
        elif selected_style == "panda":
            if state == "front" or state == "up":
                self.setText("🐼")
                self.setStyleSheet("font-size: 40px; color: black;")
        else:  # 默认猫样式
            if state == "front":
                self.setText("🐱")
                self.setStyleSheet("font-size: 40px; color: orange;")
            elif state == "up":
                self.setText("😺")
                self.setStyleSheet("font-size: 40px; color: orange;")
    
    def customize_pet(self):
        """自定义宠物（简化版，直接设置为狗样式）"""
        print("自定义宠物功能被调用")
        # 这里可以根据需要实现更复杂的自定义功能
        # 目前直接保存配置为狗样式进行测试
        try:
            config = {'selected_style': 'dog'}
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            print("宠物样式已设置为狗")
            self.set_pet_state("front")
        except Exception as e:
            print(f"保存配置失败: {e}")
    
    def load_user_config(self):
        """加载用户配置"""
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    print(f"加载配置: {config}")
                    # 根据配置设置宠物状态
                    self.set_pet_state("front")
            else:
                print("配置文件不存在，使用默认设置")
        except Exception as e:
            print(f"加载配置失败: {e}")

class PetApp:
    def __init__(self):
        # 创建宠物组件
        self.pet_widget = PetWidget()
        self.pet_widget.pet_app = self  # 设置应用引用
        
        # 显示宠物
        self.pet_widget.show()
        self.pet_widget.set_pet_state("front")
        
        print("桌面宠物应用启动成功!")

# 提醒系统（简化版）
class ReminderSystem:
    def __init__(self, parent=None):
        self.parent = parent
        print("提醒系统初始化")

if __name__ == '__main__': 
    try:
        print("创建QApplication实例...")
        app = QApplication(sys.argv) 
        print("创建PetApp实例...")
        ex = PetApp() 
        print("启动应用程序事件循环...")
        sys.exit(app.exec_())
    except Exception as e:
        print(f"应用程序运行时错误: {e}")
        import traceback
        traceback.print_exc()
        input("\n按Enter键退出...")
        sys.exit(1)