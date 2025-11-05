#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
桌面宠物应用程序
基于PyQt5实现的可交互桌面宠物
支持鼠标跟随、物理掉落和状态切换
"""

import sys
import os
import random
import math
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QMenu, QAction,
                            QMessageBox, QSystemTrayIcon, QStyle, QVBoxLayout,
                            QComboBox, QDialog, QDialogButtonBox)
from PyQt5.QtGui import QPixmap, QCursor, QIcon, QFont
from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QRect, QTimer, QEvent

class DesktopPet(QWidget):
    def __init__(self):
        super().__init__()
        # 设置窗口属性
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, False)
        
        # 初始化变量
        self.is_moving = False
        self.drag_position = QPoint()
        self.current_frame = 0
        self.animation_frames = []
        self.action_frames = []
        self.is_animating = False
        
        # 鼠标跟随相关变量
        self.follow_mouse = False  # 是否跟随鼠标
        self.follow_distance = 30  # 跟随距离
        self.follow_speed = 5  # 跟随速度
        
        # 物理掉落相关变量
        self.physics_enabled = True  # 是否启用物理效果
        self.velocity_y = 0  # 垂直速度
        self.gravity = 0.5  # 重力加速度
        self.bounce_factor = 0.6  # 弹跳系数
        self.is_on_ground = False  # 是否在地面上
        
        # 宠物状态系统
        self.pet_states = {
            "idle": "🐱",    # 空闲状态
            "happy": "😺",  # 开心状态
            "angry": "😾",  # 生气状态
            "sleepy": "😿", # 困困状态
            "hungry": "🙀", # 饥饿状态
            "playful": "😻"  # 玩耍状态
        }
        self.current_state = "idle"  # 当前状态
        
        # 创建标签用于显示宠物图片
        self.pet_label = QLabel(self)
        self.pet_label.setAlignment(Qt.AlignCenter)
        
        # 加载默认宠物图片（这里使用文字替代，实际使用时需要替换为真实图片）
        self.load_default_pet()
        
        # 创建系统托盘图标
        self.create_tray_icon()
        
        # 设置定时器，用于动画和随机动作
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(200)  # 200ms更新一次动画
        
        # 随机动作定时器
        self.action_timer = QTimer(self)
        self.action_timer.timeout.connect(self.random_action)
        self.action_timer.start(5000)  # 每5秒可能触发一次随机动作
        
        # 物理更新定时器
        self.physics_timer = QTimer(self)
        self.physics_timer.timeout.connect(self.update_physics)
        self.physics_timer.start(50)  # 50ms更新一次物理状态
        
        # 鼠标跟随定时器
        self.follow_timer = QTimer(self)
        self.follow_timer.timeout.connect(self.follow_mouse_pointer)
        self.follow_timer.start(50)  # 50ms更新一次鼠标跟随
        
        # 显示窗口
        self.resize(100, 100)
        self.show()
    
    def load_default_pet(self):
        """加载默认的宠物图片（使用文字替代）"""
        # 创建一个简单的文字标签作为宠物
        self.pet_label.setText("🐱")
        self.pet_label.setFont(QFont("SimHei", 48))
        self.pet_label.resize(100, 100)
        
        # 注意：在实际应用中，这里应该加载一系列图片来实现动画
        # 示例代码：
        # animation_dir = "animation_frames"
        # for i in range(1, 5):  # 假设有4个动画帧
        #     frame_path = os.path.join(animation_dir, f"frame_{i}.png")
        #     pixmap = QPixmap(frame_path)
        #     if not pixmap.isNull():
        #         self.animation_frames.append(pixmap)
        
        # 如果有动画帧，设置第一张
        if self.animation_frames:
            self.pet_label.setPixmap(self.animation_frames[0])
    
    def create_tray_icon(self):
        """创建系统托盘图标和菜单"""
        self.tray_icon = QSystemTrayIcon(self)
        # 使用PyQt内置图标作为托盘图标
        self.tray_icon.setIcon(self.style().standardIcon(QStyle.SP_MessageBoxInformation))
        self.tray_icon.setToolTip("桌面宠物")
        
        # 创建托盘菜单
        tray_menu = QMenu(self)
        
        # 显示/隐藏动作
        show_action = QAction("显示宠物", self)
        show_action.triggered.connect(self.show)
        
        # 添加动作
        feed_action = QAction("喂食物", self)
        feed_action.triggered.connect(self.feed_pet)
        
        play_action = QAction("陪玩", self)
        play_action.triggered.connect(self.play_with_pet)
        
        # 状态控制菜单
        state_action = QAction("设置宠物状态", self)
        state_action.triggered.connect(self.show_state_dialog)
        
        # 行为控制菜单
        follow_action = QAction(f"{'关闭' if self.follow_mouse else '开启'}鼠标跟随", self)
        follow_action.triggered.connect(self.toggle_follow_mouse)
        
        physics_action = QAction(f"{'关闭' if self.physics_enabled else '开启'}物理效果", self)
        physics_action.triggered.connect(self.toggle_physics)
        
        exit_action = QAction("退出", self)
        exit_action.triggered.connect(self.quit_app)
        
        # 添加动作到菜单
        tray_menu.addAction(show_action)
        tray_menu.addSeparator()
        tray_menu.addAction(feed_action)
        tray_menu.addAction(play_action)
        tray_menu.addAction(state_action)
        tray_menu.addSeparator()
        tray_menu.addAction(follow_action)
        tray_menu.addAction(physics_action)
        tray_menu.addSeparator()
        tray_menu.addAction(exit_action)
        
        # 设置托盘菜单
        self.tray_icon.setContextMenu(tray_menu)
        
        # 显示托盘图标
        self.tray_icon.show()
        
        # 连接信号
        self.tray_icon.activated.connect(self.tray_icon_activated)
    
    def tray_icon_activated(self, reason):
        """处理托盘图标点击事件"""
        if reason == QSystemTrayIcon.Trigger:
            # 双击托盘图标显示/隐藏宠物
            if self.isVisible():
                self.hide()
            else:
                self.show()
    
    def update_animation(self):
        """更新动画帧"""
        if self.animation_frames:
            self.current_frame = (self.current_frame + 1) % len(self.animation_frames)
            self.pet_label.setPixmap(self.animation_frames[self.current_frame])
    
    def random_action(self):
        """随机执行一些动作"""
        if not self.is_animating and random.random() < 0.3:  # 30%的概率执行随机动作
            actions = [self.move_randomly, self.show_message]
            random.choice(actions)()
    
    def move_randomly(self):
        """随机移动宠物位置"""
        screen_geo = QApplication.desktop().availableGeometry()
        pet_geo = self.geometry()
        
        # 随机生成新位置，但确保宠物不会移出屏幕
        max_x = screen_geo.width() - pet_geo.width()
        max_y = screen_geo.height() - pet_geo.height()
        
        new_x = random.randint(0, max_x)
        new_y = random.randint(0, max_y)
        
        # 使用动画平滑移动
        self.is_animating = True
        animation = QPropertyAnimation(self, b"geometry")
        animation.setDuration(1000)
        animation.setStartValue(self.geometry())
        animation.setEndValue(QRect(new_x, new_y, pet_geo.width(), pet_geo.height()))
        animation.finished.connect(self.animation_finished)
        animation.start()
    
    def animation_finished(self):
        """动画完成后的回调"""
        self.is_animating = False
    
    def show_message(self):
        """显示消息气泡"""
        messages = ["你好呀！", "陪我玩一会儿吧！", "我饿了...", "今天天气真好！"]
        message = random.choice(messages)
        self.show_temp_message(message)
    
    def update_physics(self):
        """更新物理状态，实现掉落效果"""
        if not self.physics_enabled or self.is_moving:
            return
        
        screen_geo = QApplication.desktop().availableGeometry()
        current_pos = self.pos()
        screen_bottom = screen_geo.height() - self.height()
        
        # 应用重力
        self.velocity_y += self.gravity
        
        # 计算新位置
        new_y = current_pos.y() + self.velocity_y
        
        # 检测碰撞
        if new_y >= screen_bottom:
            # 碰撞地面
            new_y = screen_bottom
            self.is_on_ground = True
            
            # 反弹效果
            self.velocity_y = -abs(self.velocity_y) * self.bounce_factor
            
            # 当速度很小时停止反弹
            if abs(self.velocity_y) < 1:
                self.velocity_y = 0
        else:
            self.is_on_ground = False
        
        # 更新位置（转换为整数）
        self.move(current_pos.x(), int(new_y))
    
    def follow_mouse_pointer(self):
        """跟随鼠标指针移动"""
        if not self.follow_mouse or self.is_moving:
            return
        
        # 获取鼠标位置
        mouse_pos = QCursor.pos()
        current_pos = self.pos()
        
        # 计算鼠标和宠物中心的距离
        pet_center_x = current_pos.x() + self.width() // 2
        pet_center_y = current_pos.y() + self.height() // 2
        
        distance_x = mouse_pos.x() - pet_center_x
        distance_y = mouse_pos.y() - pet_center_y
        distance = math.sqrt(distance_x**2 + distance_y**2)
        
        # 只有当距离超过阈值时才跟随
        if distance > self.follow_distance:
            # 计算移动方向
            direction_x = distance_x / distance
            direction_y = distance_y / distance
            
            # 计算新位置
            new_x = current_pos.x() + direction_x * self.follow_speed
            new_y = current_pos.y() + direction_y * self.follow_speed
            
            # 确保不会移出屏幕
            screen_geo = QApplication.desktop().availableGeometry()
            new_x = max(0, min(new_x, screen_geo.width() - self.width()))
            new_y = max(0, min(new_y, screen_geo.height() - self.height()))
            
            # 更新位置（转换为整数）
            self.move(int(new_x), int(new_y))
            
            # 重置物理状态，因为手动移动了
            self.is_on_ground = False
            self.velocity_y = 0
    
    def set_pet_state(self, state):
        """设置宠物状态"""
        if state in self.pet_states:
            self.current_state = state
            self.pet_label.setText(self.pet_states[state])
            print(f"宠物状态已切换为: {state}")
    
    def show_state_dialog(self):
        """显示宠物状态选择对话框"""
        dialog = QDialog(self)
        dialog.setWindowTitle("选择宠物状态")
        dialog.setGeometry(200, 200, 250, 100)
        
        layout = QVBoxLayout(dialog)
        
        combo_box = QComboBox()
        for state_name, emoji in self.pet_states.items():
            combo_box.addItem(f"{emoji} {state_name}", state_name)
        
        # 找到当前状态的索引
        for i in range(combo_box.count()):
            if combo_box.itemData(i) == self.current_state:
                combo_box.setCurrentIndex(i)
                break
        
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(lambda: self.on_state_selected(combo_box, dialog))
        buttons.rejected.connect(dialog.reject)
        
        layout.addWidget(combo_box)
        layout.addWidget(buttons)
        
        dialog.exec_()
    
    def on_state_selected(self, combo_box, dialog):
        """处理状态选择"""
        selected_state = combo_box.currentData()
        self.set_pet_state(selected_state)
        dialog.accept()
    
    def toggle_follow_mouse(self):
        """切换是否跟随鼠标"""
        self.follow_mouse = not self.follow_mouse
        status = "开启" if self.follow_mouse else "关闭"
        self.show_temp_message(f"鼠标跟随功能已{status}")
    
    def toggle_physics(self):
        """切换是否启用物理效果"""
        self.physics_enabled = not self.physics_enabled
        status = "开启" if self.physics_enabled else "关闭"
        self.show_temp_message(f"物理效果已{status}")
    
    def show_temp_message(self, message):
        """显示临时消息"""
        msg_label = QLabel(message, self)
        msg_label.setStyleSheet("background-color: rgba(255, 255, 255, 200); border-radius: 10px; padding: 5px; font-size: 12px;")
        msg_label.adjustSize()
        
        # 定位到宠物上方中央
        x_pos = (self.width() - msg_label.width()) // 2
        msg_label.move(x_pos, -msg_label.height() - 10)
        msg_label.show()
        
        # 2秒后隐藏消息
        QTimer.singleShot(2000, msg_label.hide)
    
    def feed_pet(self):
        """喂宠物的动作"""
        self.set_pet_state("happy")
        self.show_temp_message("谢谢喂食！")
        QTimer.singleShot(3000, lambda: self.set_pet_state(self.current_state))
    
    def play_with_pet(self):
        """陪宠物玩的动作"""
        self.set_pet_state("playful")
        self.move_randomly()
        QTimer.singleShot(3000, lambda: self.set_pet_state(self.current_state))
    
    def quit_app(self):
        """退出应用程序"""
        reply = QMessageBox.question(self, "退出", "确定要退出桌面宠物吗？",
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.tray_icon.hide()
            QApplication.quit()
    
    def mousePressEvent(self, event):
        """鼠标按下事件，用于拖动宠物和情绪反馈"""
        if event.button() == Qt.LeftButton:
            self.is_moving = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            
            # 添加点击时的情绪反馈
            # 检查是否是双击，双击已经有自己的功能
            if not self.sender() and event.type() != QEvent.MouseButtonDblClick:
                # 随机选择一个情绪状态（排除idle状态）
                emotional_states = [state for state in self.pet_states.keys() if state != "idle"]
                if emotional_states:
                    # 有更高概率显示高兴状态，增加用户体验
                    weights = [0.5 if state == "happy" else 0.1 for state in emotional_states]
                    random_state = random.choices(emotional_states, weights=weights, k=1)[0]
                    
                    # 设置临时情绪状态
                    original_state = self.current_state
                    self.set_pet_state(random_state)
                    
                    # 2秒后恢复原始状态
                    QTimer.singleShot(2000, lambda: self.set_pet_state(original_state))
                    
                    # 显示相应的消息
                    emotion_messages = {
                        "happy": "真开心！",
                        "angry": "别戳我！",
                        "sleepy": "好困...",
                        "hungry": "我饿了！",
                        "playful": "来玩呀！"
                    }
                    if random_state in emotion_messages:
                        self.show_temp_message(emotion_messages[random_state])
            
            event.accept()
    
    def mouseMoveEvent(self, event):
        """鼠标移动事件，用于拖动宠物"""
        if self.is_moving and event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
    
    def mouseReleaseEvent(self, event):
        """鼠标释放事件，结束拖动"""
        self.is_moving = False
    
    def contextMenuEvent(self, event):
        """右键菜单事件"""
        menu = QMenu(self)
        
        # 互动操作菜单
        feed_action = QAction("喂食物", self)
        feed_action.triggered.connect(self.feed_pet)
        
        play_action = QAction("陪玩", self)
        play_action.triggered.connect(self.play_with_pet)
        
        # 状态控制菜单
        state_action = QAction("设置宠物状态", self)
        state_action.triggered.connect(self.show_state_dialog)
        
        # 行为控制菜单
        follow_action = QAction(f"{'关闭' if self.follow_mouse else '开启'}鼠标跟随", self)
        follow_action.triggered.connect(self.toggle_follow_mouse)
        
        physics_action = QAction(f"{'关闭' if self.physics_enabled else '开启'}物理效果", self)
        physics_action.triggered.connect(self.toggle_physics)
        
        # 显示/隐藏菜单
        hide_action = QAction("隐藏", self)
        hide_action.triggered.connect(self.hide)
        
        exit_action = QAction("退出", self)
        exit_action.triggered.connect(self.quit_app)
        
        # 添加菜单
        menu.addAction(feed_action)
        menu.addAction(play_action)
        menu.addSeparator()
        menu.addAction(state_action)
        menu.addSeparator()
        menu.addAction(follow_action)
        menu.addAction(physics_action)
        menu.addSeparator()
        menu.addAction(hide_action)
        menu.addAction(exit_action)
        
        menu.exec_(event.globalPos())
    
    def mouseDoubleClickEvent(self, event):
        """双击事件，切换鼠标跟随"""
        if event.button() == Qt.LeftButton:
            self.toggle_follow_mouse()
            event.accept()

# 使用说明文档
def create_readme():
    """创建使用说明文档"""
    readme_content = """# 桌面宠物使用说明

## 功能介绍
这是一个基于PyQt5的简单桌面宠物应用程序。宠物会在桌面上活动，你可以和它互动。

## 安装依赖
```bash
pip install PyQt5
```

## 使用方法
1. 确保已安装Python 3和PyQt5
2. 运行程序：
   ```bash
   python desktop_pet.py
   ```
3. 基本操作：
   - 拖动：使用鼠标左键拖动宠物到任意位置
   - 右键菜单：右键点击宠物可以看到操作菜单
   - 系统托盘：程序会在系统托盘中显示图标，可以从那里控制宠物

## 互动功能
- 喂食物：让宠物显示满足的表情
- 陪玩：宠物会高兴并随机移动
- 隐藏/显示：可以暂时隐藏宠物

## 自定义宠物
要使用自己的图片作为宠物，请按照以下步骤操作：

1. 创建一个animation_frames文件夹
2. 在文件夹中放入一系列连续的图片帧
3. 修改代码中的load_default_pet方法，加载你的图片

示例：
```python
def load_default_pet(self):
    # 加载动画帧
    animation_dir = "animation_frames"
    for i in range(1, 11):  # 假设有10个动画帧
        frame_path = os.path.join(animation_dir, f"frame_{i}.png")
        if os.path.exists(frame_path):
            pixmap = QPixmap(frame_path)
            if not pixmap.isNull():
                # 调整图片大小
                pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.animation_frames.append(pixmap)
    
    # 如果有动画帧，设置第一张
    if self.animation_frames:
        self.pet_label.setPixmap(self.animation_frames[0])
        self.resize(self.animation_frames[0].width(), self.animation_frames[0].height())
```

## 注意事项
- 确保图片格式正确（推荐PNG格式，支持透明背景）
- 图片尺寸不宜过大，建议控制在200x200像素以内
- 如果程序无法运行，请检查是否正确安装了PyQt5
"""
    
    # 写入README文件
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

# 主程序入口
if __name__ == "__main__":
    # 创建说明文档
    create_readme()
    
    # 启动应用程序
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 允许程序在主窗口关闭后继续运行
    
    # 创建桌面宠物实例
    pet = DesktopPet()
    
    # 运行应用程序
    sys.exit(app.exec_())