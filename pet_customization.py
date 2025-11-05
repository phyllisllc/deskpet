#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
宠物图形自定义模块
提供宠物图形的选择、预览和配置保存功能
"""

import os
import json
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                           QPushButton, QListWidget, QListWidgetItem, 
                           QFileDialog, QMessageBox, QGroupBox, QSplitter,
                           QFrame, QScrollArea)
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize

class PetCustomizationDialog(QDialog):
    """宠物图形自定义对话框"""
    
    # 默认宠物样式定义
    DEFAULT_STYLES = {
        "default": {
            "name": "默认猫咪",
            "emoji": True,
            "front": "🐱",
            "up": "😺",
            "drop": "😾",
            "front_size": (150, 150),
            "up_size": (180, 180),
            "drop_size": (170, 170)
        },
        "dog": {
            "name": "可爱小狗",
            "emoji": True,
            "front": "🐶",
            "up": "🐕",
            "drop": "🐾",
            "front_size": (150, 150),
            "up_size": (180, 180),
            "drop_size": (170, 170)
        },
        "panda": {
            "name": "国宝熊猫",
            "emoji": True,
            "front": "🐼",
            "up": "🐼",
            "drop": "🐼",
            "front_size": (160, 160),
            "up_size": (190, 190),
            "drop_size": (180, 180)
        }
    }
    
    # 配置文件路径
    CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pet_config.json")
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("自定义宠物图形")
        self.setWindowIcon(QIcon())
        self.resize(800, 600)
        
        # 当前选中的样式
        self.selected_style = None
        self.custom_images = {}
        
        # 加载用户配置
        self.load_config()
        
        # 初始化UI
        self.init_ui()
    
    def init_ui(self):
        """初始化用户界面"""
        main_layout = QVBoxLayout(self)
        
        # 创建分隔器，分为左侧选择区和右侧预览区
        splitter = QSplitter(Qt.Horizontal)
        
        # 左侧选择区域
        left_frame = QFrame()
        left_layout = QVBoxLayout(left_frame)
        
        # 样式列表组
        styles_group = QGroupBox("宠物样式选择")
        styles_layout = QVBoxLayout(styles_group)
        
        self.style_list = QListWidget()
        self.style_list.setIconSize(QSize(50, 50))
        
        # 添加默认样式到列表
        for style_id, style_data in self.DEFAULT_STYLES.items():
            item = QListWidgetItem(style_data["name"])
            # 使用emoji作为图标
            item.setData(Qt.UserRole, style_id)
            self.style_list.addItem(item)
        
        # 如果有自定义样式，也添加到列表
        # 这里可以扩展为从配置文件加载更多样式
        
        self.style_list.currentItemChanged.connect(self.on_style_selected)
        
        styles_layout.addWidget(self.style_list)
        left_layout.addWidget(styles_group)
        
        # 自定义图片按钮组
        custom_group = QGroupBox("自定义图片")
        custom_layout = QVBoxLayout(custom_group)
        
        # 各个状态的图片选择按钮
        self.front_button = QPushButton("选择正面图片 (front.png)")
        self.up_button = QPushButton("选择活跃图片 (up.png)")
        self.drop_button = QPushButton("选择掉落图片 (drop.png)")
        
        self.front_button.clicked.connect(lambda: self.select_image("front"))
        self.up_button.clicked.connect(lambda: self.select_image("up"))
        self.drop_button.clicked.connect(lambda: self.select_image("drop"))
        
        custom_layout.addWidget(self.front_button)
        custom_layout.addWidget(self.up_button)
        custom_layout.addWidget(self.drop_button)
        
        left_layout.addWidget(custom_group)
        
        # 设置左侧区域最小宽度
        left_frame.setMinimumWidth(300)
        splitter.addWidget(left_frame)
        
        # 右侧预览区域
        right_frame = QFrame()
        right_layout = QVBoxLayout(right_frame)
        
        preview_group = QGroupBox("预览效果")
        preview_layout = QVBoxLayout(preview_group)
        
        # 状态预览标签
        self.status_label = QLabel("请选择一个宠物样式进行预览")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("font-size: 16px; color: #666;")
        
        # 预览区域滚动条
        scroll_area = QScrollArea()
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        
        # 三种状态的预览
        self.preview_widget = QLabel()
        self.preview_widget.setAlignment(Qt.AlignCenter)
        self.preview_widget.setMinimumHeight(300)
        
        scroll_layout.addWidget(self.preview_widget)
        scroll_content.setLayout(scroll_layout)
        scroll_area.setWidget(scroll_content)
        scroll_area.setWidgetResizable(True)
        
        preview_layout.addWidget(self.status_label)
        preview_layout.addWidget(scroll_area)
        
        right_layout.addWidget(preview_group)
        
        # 添加右侧区域到分隔器
        splitter.addWidget(right_frame)
        
        # 设置分隔器比例
        splitter.setSizes([300, 500])
        
        main_layout.addWidget(splitter)
        
        # 底部按钮
        button_layout = QHBoxLayout()
        
        self.save_button = QPushButton("保存设置")
        self.apply_button = QPushButton("应用设置")
        cancel_button = QPushButton("取消")
        
        self.save_button.clicked.connect(self.save_settings)
        self.apply_button.clicked.connect(self.apply_settings)
        cancel_button.clicked.connect(self.reject)
        
        button_layout.addStretch()
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.apply_button)
        button_layout.addWidget(cancel_button)
        
        main_layout.addLayout(button_layout)
        
        # 默认选中第一个样式
        if self.style_list.count() > 0:
            self.style_list.setCurrentRow(0)
    
    def on_style_selected(self, current, previous):
        """当选择样式时更新预览"""
        if current:
            style_id = current.data(Qt.UserRole)
            self.selected_style = style_id
            self.update_preview()
    
    def update_preview(self):
        """更新预览窗口"""
        if not self.selected_style:
            return
        
        # 获取选中的样式数据
        if self.selected_style in self.DEFAULT_STYLES:
            style_data = self.DEFAULT_STYLES[self.selected_style]
            
            # 更新状态标签
            self.status_label.setText(f"当前预览: {style_data['name']}")
            
            # 根据样式类型显示预览
            if style_data["emoji"]:
                # 显示emoji预览
                self.preview_widget.setText(style_data["front"])
                self.preview_widget.setStyleSheet(f"font-size: {style_data['front_size'][0]}px;")
                self.preview_widget.setMinimumSize(*style_data['front_size'])
            else:
                # 显示图片预览（如果有）
                pass
        
    def select_image(self, image_type):
        """选择自定义图片"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, f"选择{image_type}图片", "", "图片文件 (*.png *.jpg *.jpeg *.gif *.bmp)")
        
        if file_path:
            # 保存选择的图片路径
            self.custom_images[image_type] = file_path
            
            # 更新按钮文本以显示文件名
            button = getattr(self, f"{image_type}_button")
            button.setText(f"已选择: {os.path.basename(file_path)}")
            
            # 如果当前没有选择样式，使用"自定义"样式
            if not self.selected_style:
                self.selected_style = "custom"
            
            # 更新预览
            self.update_custom_preview(image_type)
    
    def update_custom_preview(self, image_type):
        """更新自定义图片的预览"""
        if image_type in self.custom_images:
            pixmap = QPixmap(self.custom_images[image_type])
            if not pixmap.isNull():
                # 缩放图片以适应预览窗口
                scaled_pixmap = pixmap.scaled(
                    200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.preview_widget.setPixmap(scaled_pixmap)
                self.preview_widget.setText("")
                self.status_label.setText(f"预览自定义{image_type}图片")
    
    def load_config(self):
        """加载用户配置"""
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.selected_style = config.get("selected_style", "default")
                    self.custom_images = config.get("custom_images", {})
        except Exception as e:
            print(f"加载配置失败: {e}")
    
    def save_settings(self):
        """保存设置到配置文件"""
        config = {
            "selected_style": self.selected_style,
            "custom_images": self.custom_images
        }
        
        try:
            with open(self.CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            
            QMessageBox.information(self, "保存成功", "宠物图形设置已成功保存！")
        except Exception as e:
            QMessageBox.warning(self, "保存失败", f"无法保存设置: {e}")
    
    def apply_settings(self):
        """应用设置并关闭对话框"""
        self.save_settings()
        self.accept()
    
    def get_selected_style(self):
        """获取选中的样式信息
        
        Returns:
            dict: 包含选中样式信息的字典
        """
        if not self.selected_style:
            return self.DEFAULT_STYLES["default"]
        
        if self.selected_style in self.DEFAULT_STYLES:
            return self.DEFAULT_STYLES[self.selected_style].copy()
        else:
            # 返回自定义样式信息
            custom_style = self.DEFAULT_STYLES["default"].copy()
            custom_style["name"] = "自定义样式"
            custom_style["emoji"] = False
            for img_type, path in self.custom_images.items():
                if hasattr(custom_style, img_type):
                    setattr(custom_style, img_type, path)
            return custom_style

# 测试代码
if __name__ == "__main__":
    import sys
    from PyQt5.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    dialog = PetCustomizationDialog()
    if dialog.exec_():
        style = dialog.get_selected_style()
        print(f"已选择样式: {style['name']}")
    sys.exit(app.exec_())