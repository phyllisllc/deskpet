#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
详细调试脚本 - 逐步测试PetWidget和PetApp类
"""

import sys
import os
from PyQt5.QtWidgets import QApplication

def test_pet_widget():
    """测试PetWidget类的初始化"""
    print("测试PetWidget类初始化...")
    try:
        from pet_template import PetWidget
        print("创建PetWidget实例...")
        widget = PetWidget()
        print("PetWidget实例创建成功!")
        
        # 测试set_pet_state方法
        print("测试set_pet_state方法...")
        widget.set_pet_state("front")
        print("set_pet_state方法调用成功!")
        
        return True
    except Exception as e:
        print(f"PetWidget测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_reminder_system():
    """测试ReminderSystem类"""
    print("\n测试ReminderSystem类...")
    try:
        from reminder_system import ReminderSystem
        print("创建ReminderSystem实例...")
        reminder = ReminderSystem()
        print("ReminderSystem实例创建成功!")
        return True
    except Exception as e:
        print(f"ReminderSystem测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_customization_dialog():
    """测试PetCustomizationDialog类"""
    print("\n测试PetCustomizationDialog类...")
    try:
        from pet_customization import PetCustomizationDialog
        print("PetCustomizationDialog类导入成功!")
        return True
    except Exception as e:
        print(f"PetCustomizationDialog测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主调试函数"""
    print("详细调试桌面宠物应用...")
    
    # 创建QApplication实例
    app = QApplication(sys.argv)
    
    # 1. 测试PetWidget
    test_pet_widget()
    
    # 2. 测试ReminderSystem
    test_reminder_system()
    
    # 3. 测试PetCustomizationDialog
    test_customization_dialog()
    
    print("\n详细测试完成! 请检查上述输出以查找具体问题")
    
if __name__ == "__main__":
    main()