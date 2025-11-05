#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
逐步测试脚本 - 构建一个简化但完整的PetWidget和PetApp实现
"""

import sys
import os

class TestStep:
    """测试步骤管理器"""
    current_step = 0
    
    @classmethod
    def next(cls):
        cls.current_step += 1
        print(f"\n=== 测试步骤 {cls.current_step} ===")
    
    @classmethod
    def info(cls, message):
        print(f"[步骤 {cls.current_step}] {message}")
    
    @classmethod
    def success(cls, message="完成"):
        print(f"✓ [步骤 {cls.current_step}] {message}")
    
    @classmethod
    def error(cls, message):
        print(f"✗ [步骤 {cls.current_step}] {message}")
        raise Exception(message)

def test_step_by_step():
    """逐步测试各个功能"""
    try:
        # 步骤1: 导入基本模块
        TestStep.next()
        TestStep.info("导入PyQt5模块...")
        from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMenu
        from PyQt5.QtCore import Qt, QPoint
        from PyQt5.QtGui import QCursor
        TestStep.success("PyQt5模块导入成功")
        
        # 步骤2: 创建简化的PetWidget类
        TestStep.next()
        TestStep.info("创建简化的PetWidget类...")
        
        class SimplePetWidget(QLabel):
            def __init__(self):
                super().__init__()
                TestStep.info("初始化PetWidget...")
                self.initUI()
                self.initDrag()
                TestStep.success("PetWidget初始化完成")
            
            def initUI(self):
                TestStep.info("设置窗口属性...")
                self.setText("🐱")
                self.setWindowFlags(Qt.Window | Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
                self.setAttribute(Qt.WA_TranslucentBackground)
                self.setStyleSheet("font-size: 40px;")
                self.resize(100, 100)
                self.move(100, 100)
                self.setAlignment(Qt.AlignCenter)
                self.show()
                TestStep.success("窗口属性设置完成")
            
            def initDrag(self):
                TestStep.info("初始化拖拽功能...")
                self.is_dragging = False
                self.drag_position = QPoint()
                TestStep.success("拖拽功能初始化完成")
            
            def mousePressEvent(self, event):
                if event.button() == Qt.LeftButton:
                    self.is_dragging = True
                    self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
                    event.accept()
                elif event.button() == Qt.RightButton:
                    TestStep.info("右键菜单显示")
            
            def mouseMoveEvent(self, event):
                if self.is_dragging and event.buttons() == Qt.LeftButton:
                    self.move(event.globalPos() - self.drag_position)
                    event.accept()
            
            def mouseReleaseEvent(self, event):
                if event.button() == Qt.LeftButton:
                    self.is_dragging = False
            
            def set_pet_state(self, state):
                TestStep.info(f"设置宠物状态为: {state}")
                if state == "front":
                    self.setText("🐱")
                elif state == "up":
                    self.setText("😺")
                TestStep.success(f"宠物状态设置为: {state}")
        
        # 步骤3: 创建简化的PetApp类
        TestStep.next()
        TestStep.info("创建简化的PetApp类...")
        
        class SimplePetApp:
            def __init__(self):
                TestStep.info("初始化PetApp...")
                self.pet_widget = SimplePetWidget()
                TestStep.success("PetApp初始化完成")
            
            def run(self):
                TestStep.info("启动应用...")
                # 设置初始状态
                self.pet_widget.set_pet_state("front")
                TestStep.success("应用启动成功")
        
        # 步骤4: 创建应用实例并运行
        TestStep.next()
        TestStep.info("创建QApplication实例...")
        app = QApplication([])
        TestStep.success("QApplication创建成功")
        
        TestStep.info("创建PetApp实例...")
        pet_app = SimplePetApp()
        TestStep.success("PetApp创建成功")
        
        TestStep.info("运行应用...")
        pet_app.run()
        
        print("\n✅ 所有测试步骤都成功完成!")
        print("宠物窗口已显示。按Ctrl+C关闭窗口退出测试。")
        
        # 运行事件循环
        sys.exit(app.exec_())
        
    except Exception as e:
        TestStep.error(f"测试失败: {type(e).__name__}: {e}")
        import traceback
        print("\n详细错误信息:")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("开始逐步测试桌面宠物应用...")
    test_step_by_step()