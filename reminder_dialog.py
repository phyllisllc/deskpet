#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提醒对话框模块
基于PyQt5实现的高级提醒设置对话框
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QPushButton, QTimeEdit, QMessageBox, QDateEdit, QTextEdit,
    QGroupBox, QSpacerItem, QSizePolicy
)
from PyQt5.QtCore import QTime, QDate, Qt
from PyQt5.QtGui import QFont


class EnhancedReminderDialog(QDialog):
    """增强版提醒设置对话框类"""
    
    def __init__(self, parent=None, reminder_data=None):
        """初始化提醒对话框
        
        Args:
            parent: 父窗口组件
            reminder_data: 预填充的提醒数据，字典格式
        """
        super().__init__(parent)
        # 确保中文正常显示
        self.setWindowTitle('设置提醒')
        self.resize(600, 450)
        self.reminder_data = reminder_data or {}
        self.initUI()
    
    def initUI(self):
        """初始化用户界面"""
        # 创建主布局并设置边距和间距
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # 设置字体样式
        label_font = QFont()
        label_font.setPointSize(12)
        label_font.setBold(True)
        
        input_font = QFont()
        input_font.setPointSize(12)
        
        # 创建日期和时间组
        datetime_group = QGroupBox("提醒时间")
        datetime_layout = QHBoxLayout()
        datetime_layout.setSpacing(15)
        
        # 日期选择
        date_label = QLabel('日期:')
        date_label.setFont(label_font)
        self.date_edit = QDateEdit()
        self.date_edit.setFont(input_font)
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        
        # 时间选择
        time_label = QLabel('时间:')
        time_label.setFont(label_font)
        self.time_edit = QTimeEdit()
        self.time_edit.setFont(input_font)
        self.time_edit.setTime(QTime.currentTime())
        self.time_edit.setDisplayFormat("HH:mm")
        
        # 添加到日期时间布局
        datetime_layout.addWidget(date_label)
        datetime_layout.addWidget(self.date_edit)
        datetime_layout.addWidget(time_label)
        datetime_layout.addWidget(self.time_edit)
        datetime_layout.addStretch()
        datetime_group.setLayout(datetime_layout)
        
        # 创建提醒内容组
        content_group = QGroupBox("提醒内容")
        content_layout = QVBoxLayout()
        
        content_label = QLabel('内容:')
        content_label.setFont(label_font)
        
        self.content_edit = QTextEdit()
        self.content_edit.setFont(input_font)
        self.content_edit.setPlaceholderText("请输入提醒内容...")
        self.content_edit.setMinimumHeight(100)
        
        # 提示标签
        self.hint_label = QLabel("提示: 输入有效的提醒内容和时间")
        self.hint_label.setStyleSheet("color: #666666; font-size: 10px;")
        
        content_layout.addWidget(content_label)
        content_layout.addWidget(self.content_edit)
        content_layout.addWidget(self.hint_label)
        content_group.setLayout(content_layout)
        
        # 创建按钮布局
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        # 按钮样式
        button_font = QFont()
        button_font.setPointSize(12)
        
        self.save_button = QPushButton('保存')
        self.save_button.setFont(button_font)
        self.save_button.setMinimumHeight(40)
        self.save_button.setStyleSheet("background-color: #4CAF50; color: white; border-radius: 5px;")
        self.save_button.clicked.connect(self.validate_and_accept)
        
        cancel_button = QPushButton('取消')
        cancel_button.setFont(button_font)
        cancel_button.setMinimumHeight(40)
        cancel_button.setStyleSheet("background-color: #f44336; color: white; border-radius: 5px;")
        cancel_button.clicked.connect(self.reject)
        
        button_layout.addStretch()
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(cancel_button)
        
        # 添加所有组件到主布局
        main_layout.addWidget(datetime_group)
        main_layout.addWidget(content_group)
        main_layout.addLayout(button_layout)
        
        # 设置主布局
        self.setLayout(main_layout)
        
        # 如果有预填充数据，设置到控件中
        self._set_initial_data()
    
    def _set_initial_data(self):
        """设置初始数据到界面控件"""
        if 'date' in self.reminder_data:
            self.date_edit.setDate(self.reminder_data['date'])
        
        if 'time' in self.reminder_data:
            self.time_edit.setTime(self.reminder_data['time'])
        
        if 'content' in self.reminder_data:
            self.content_edit.setPlainText(self.reminder_data['content'])
    
    def validate_and_accept(self):
        """验证输入并接受对话框"""
        # 验证提醒内容
        content = self.content_edit.toPlainText().strip()
        if not content:
            QMessageBox.warning(self, "输入错误", "请输入提醒内容")
            self.content_edit.setFocus()
            return
        
        # 验证日期（可选：检查是否为过去的时间）
        selected_date = self.date_edit.date()
        selected_time = self.time_edit.time()
        
        current_date = QDate.currentDate()
        current_time = QTime.currentTime()
        
        # 如果选择的是今天，检查时间是否已过
        if selected_date == current_date and selected_time <= current_time:
            reply = QMessageBox.question(
                self, 
                "时间已过", 
                "您选择的时间已过，是否继续？",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.No:
                return
        
        # 验证通过，接受对话框
        self.accept()
    
    def get_reminder_data(self):
        """获取提醒数据
        
        Returns:
            dict: 包含日期、时间和内容的字典
        """
        return {
            'date': self.date_edit.date(),
            'time': self.time_edit.time(),
            'content': self.content_edit.toPlainText().strip()
        }


# 保留原有类名以保持兼容性
ReminderDialog = EnhancedReminderDialog


if __name__ == '__main__':
    """测试提醒对话框"""
    import sys
    from PyQt5.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    # 设置应用程序样式
    app.setStyle('Fusion')
    
    dialog = ReminderDialog()
    if dialog.exec_() == QDialog.Accepted:
        data = dialog.get_reminder_data()
        print(f"提醒日期: {data['date'].toString('yyyy-MM-dd')}")
        print(f"提醒时间: {data['time'].toString('HH:mm')}")
        print(f"提醒内容: {data['content']}")
    
    sys.exit(app.exec_())