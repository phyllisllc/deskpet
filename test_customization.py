#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试宠物自定义功能的配置保存和加载
"""

import os
import json
from PyQt5.QtWidgets import QApplication, QMessageBox
from pet_customization import PetCustomizationDialog

# 配置文件路径
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pet_config.json")

def test_config():
    """测试配置文件的创建和读取"""
    print("开始测试宠物自定义功能...")
    
    # 测试配置文件路径
    print(f"配置文件路径: {CONFIG_FILE}")
    
    # 检查配置文件是否存在
    if os.path.exists(CONFIG_FILE):
        print("配置文件已存在，尝试读取...")
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
                print(f"成功读取配置文件: {config}")
        except Exception as e:
            print(f"读取配置文件失败: {e}")
    else:
        print("配置文件不存在")
    
    # 创建一个简单的配置进行测试
    test_config = {
        "selected_style": "dog",
        "custom_images": {}
    }
    
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(test_config, f, ensure_ascii=False, indent=2)
        print("成功写入测试配置文件")
        
        # 再次读取验证
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = json.load(f)
            print(f"验证配置文件内容: {config}")
    except Exception as e:
        print(f"写入配置文件失败: {e}")
    
    print("测试完成！")

if __name__ == "__main__":
    # 创建一个QApplication实例（必要时用于PyQt组件）
    app = QApplication([])
    
    # 执行测试
    test_config()
    
    # 显示成功消息
    msg = QMessageBox()
    msg.setWindowTitle("测试完成")
    msg.setText("宠物自定义功能测试完成！\n请查看控制台输出以了解详细结果。")
    msg.exec_()