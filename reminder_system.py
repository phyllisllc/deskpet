#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提醒系统模块
基于PyQt5实现的提醒管理和定时触发功能
"""

from PyQt5.QtCore import QTimer, QTime, QDate, QObject, pyqtSignal
from PyQt5.QtWidgets import QMessageBox, QWidget
from reminder_dialog import ReminderDialog


class ReminderSystem(QObject):
    """提醒系统类
    
    管理多个提醒，定时检查并触发提醒通知
    """
    
    # 提醒触发信号
    reminder_triggered = pyqtSignal(str)  # 传递提醒内容
    
    def __init__(self, parent=None):
        """初始化提醒系统
        
        Args:
            parent: 父对象
        """
        super().__init__(parent)
        self.parent = parent
        self.reminders = []  # 存储提醒列表
        self.check_timer = QTimer(self)
        self.check_timer.timeout.connect(self.check_reminders)
        self.check_timer.start(60000)  # 每分钟检查一次
        
        # 添加新的属性
        self.reminder_timer = QTimer(self)  # 定时器
        self.reminder_content = ""  # 提醒内容
        self.reminder_time = None  # 提醒时间
        
        # 连接定时器超时信号
        self.reminder_timer.timeout.connect(self.on_reminder_timer_timeout)
        
    def show_reminder_dialog(self):
        """显示提醒设置对话框
        
        Returns:
            dict or None: 用户设置的提醒数据，如果取消则返回None
        """
        # 使用新的setup_reminder方法
        self.setup_reminder()
        return None
    
    def add_reminder(self, reminder_data):
        """添加新提醒
        
        Args:
            reminder_data: 包含日期、时间和内容的提醒数据
        """
        # 确保数据完整性
        if 'date' not in reminder_data or 'time' not in reminder_data or 'content' not in reminder_data:
            print("警告: 提醒数据不完整，无法添加")
            return
        
        self.reminders.append(reminder_data)
        print(f"已添加提醒: {reminder_data['date'].toString('yyyy-MM-dd')} {reminder_data['time'].toString('HH:mm')} - {reminder_data['content']}")
    
    def check_reminders(self):
        """检查是否有需要触发的提醒"""
        current_date = QDate.currentDate()
        current_time = QTime.currentTime()
        triggered_indices = []
        
        # 检查每个提醒
        for i, reminder in enumerate(self.reminders):
            reminder_date = reminder['date']
            reminder_time = reminder['time']
            
            # 如果日期已过期，标记为删除
            if reminder_date < current_date:
                triggered_indices.append(i)
                continue
            
            # 如果是今天且时间到了，触发提醒
            if reminder_date == current_date and reminder_time == current_time:
                self.trigger_reminder(reminder)
                triggered_indices.append(i)
        
        # 删除已触发的提醒（从后往前删除，避免索引问题）
        for i in reversed(triggered_indices):
            del self.reminders[i]
    
    def trigger_reminder(self, reminder):
        """触发提醒
        
        Args:
            reminder: 要触发的提醒数据
        """
        content = reminder['content']
        
        # 发送提醒信号
        self.reminder_triggered.emit(content)
        
        # 显示消息框通知
        QMessageBox.information(
            self.parent,
            "提醒",
            content,
            QMessageBox.Ok
        )
    
    def get_all_reminders(self):
        """获取所有提醒
        
        Returns:
            list: 提醒数据列表
        """
        return self.reminders
    
    def clear_all_reminders(self):
        """清除所有提醒"""
        self.reminders.clear()
        print("已清除所有提醒")
    
    def setup_reminder(self):
        """设置提醒
        
        弹出提醒设置对话框，设置定时器
        """
        dialog = ReminderDialog(self.parent)  # 弹出提醒设置对话框
        if dialog.exec_():
            reminder_data = dialog.get_reminder_data()
            current_time = QTime.currentTime()
            reminder_time = reminder_data['time']
            reminder_content = reminder_data['content']
            
            # 计算距离提醒时间的毫秒数
            msec_to_reminder = current_time.msecsTo(reminder_time) - 5000
            if msec_to_reminder < 0:
                msec_to_reminder += 24 * 60 * 60 * 1000
            
            self.reminder_content = reminder_content
            self.reminder_time = reminder_time
            self.reminder_timer.start(msec_to_reminder)  # 启动定时器
            print(f"已设置提醒: {reminder_time.toString('HH:mm')} - {reminder_content}")
    
    def on_reminder_timer_timeout(self):
        """处理提醒定时器超时
        
        当定时器超时时，触发提醒
        """
        # 使用新的show_reminder方法显示提醒
        self.show_reminder()
        # 重置属性
        self.reminder_time = None
        self.reminder_content = ""
        
    def show_reminder(self):
        """显示提醒消息框
        
        停止定时器并显示提醒内容，同时调整宠物位置
        """
        self.reminder_timer.stop()
        msg = QMessageBox(self.parent)
        msg.setWindowTitle("提醒")
        msg.setText(self.reminder_content)
        # 获取屏幕中心位置
        screen_center = QApplication.desktop().screenGeometry().center()
        msg_x = screen_center.x() - 200
        msg_y = screen_center.y() - 400
        msg.move(msg_x, msg_y)
        # 将宠物移动到消息框上边
        if hasattr(self.parent, 'move'):
            # 计算宠物位置，确保宠物完全显示在消息框上方
            # 宠物在'up'状态下约220px高，预留一些间距
            pet_y = msg_y - 250  # 调整为更合理的偏移量
            # 确保宠物不会移出屏幕顶部
            if pet_y < 0:
                pet_y = 0
            # 居中对齐宠物和消息框
            self.parent.move(msg_x, pet_y)
        msg.exec_()


# 演示提醒系统的使用示例
if __name__ == '__main__':
    import sys
    from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QLabel
    
    class DemoWindow(QMainWindow):
        """演示窗口类"""
        
        def __init__(self):
            super().__init__()
            self.initUI()
        
        def initUI(self):
            """初始化用户界面"""
            self.setWindowTitle('提醒系统演示')
            self.setGeometry(300, 300, 300, 200)
            
            # 创建中心部件
            central_widget = QWidget()
            self.setCentralWidget(central_widget)
            
            # 创建布局
            layout = QVBoxLayout(central_widget)
            
            # 创建标签
            self.status_label = QLabel('点击下方按钮设置新提醒')
            layout.addWidget(self.status_label)
            
            # 创建按钮
            add_button = QPushButton('添加新提醒')
            add_button.clicked.connect(self.add_new_reminder)
            layout.addWidget(add_button)
            
            clear_button = QPushButton('清除所有提醒')
            clear_button.clicked.connect(self.clear_reminders)
            layout.addWidget(clear_button)
            
            # 初始化提醒系统
            self.reminder_system = ReminderSystem(self)
            self.reminder_system.reminder_triggered.connect(self.on_reminder_triggered)
        
        def add_new_reminder(self):
            """添加新提醒"""
            reminder_data = self.reminder_system.show_reminder_dialog()
            if reminder_data:
                self.status_label.setText(f"已设置提醒: {reminder_data['date'].toString('yyyy-MM-dd')} {reminder_data['time'].toString('HH:mm')}")
        
        def clear_reminders(self):
            """清除所有提醒"""
            self.reminder_system.clear_all_reminders()
            self.status_label.setText('所有提醒已清除')
        
        def on_reminder_triggered(self, content):
            """提醒触发处理
            
            Args:
                content: 提醒内容
            """
            print(f"收到提醒: {content}")
    
    # 启动应用
    app = QApplication(sys.argv)
    window = DemoWindow()
    window.show()
    sys.exit(app.exec_())