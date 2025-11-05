#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
桌面宠物应用程序
基于PyQt5实现的可拖拽宠物组件
"""

import sys
import os
import traceback

# 添加详细的导入错误处理
print("开始导入模块...")
try:
    from PyQt5.QtWidgets import QApplication, QWidget, QLabel
    from PyQt5.QtGui import QPixmap
    from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
    print("PyQt5模块导入成功!")
except Exception as e:
    print(f"PyQt5模块导入失败: {e}")
    traceback.print_exc()
    sys.exit(1)

# 导入提醒系统
try:
    from reminder_system import ReminderSystem
    print("reminder_system模块导入成功!")
except Exception as e:
    print(f"reminder_system模块导入失败: {e}")
    traceback.print_exc()
    # 不退出，继续执行以测试其他功能

class PetWidget(QLabel): 
    """桌面宠物组件类，继承自QLabel
    
    实现桌面宠物的初始化、鼠标事件处理以及动画效果，
    支持三种状态图片：front.png、up.png 和 drop.png
    支持自定义宠物图形和emoji样式
    """
    
    # 配置文件路径
    CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pet_config.json")
    
    def __init__(self, parent=None): 
        super().__init__(parent) 
        
        # 初始化样式相关属性
        self.style_data = None
        self.use_emoji = True
        self.custom_images = {}
        
        # 设置每张图片的目标大小
        self.front_pixmap_size = (200, 200)  # 调整为更适合桌面宠物的尺寸
        self.up_pixmap_size = (220, 220)
        self.drop_pixmap_size = (210, 210)
        
        # 预加载默认图像
        self.load_images()
        
        # 加载用户配置
        self.load_user_config()
    
    def load_images(self):
        """加载宠物图像"""
        # 确保图片目录存在
        if not os.path.exists('image'):
            os.makedirs('image')
            print("创建了图片目录: 'image'")
            # 由于没有实际图片文件，使用空的QPixmap作为替代
            self.front_pixmap = QPixmap()
            self.up_pixmap = QPixmap()
            self.drop_pixmap = QPixmap()
        else:
            # 预加载三种状态的图像
            self.front_pixmap = QPixmap(os.path.join('image', 'front.png')) 
            self.up_pixmap = QPixmap(os.path.join('image', 'up.png')) 
            self.drop_pixmap = QPixmap(os.path.join('image', 'drop.png')) 

        # 检查图片是否加载成功并输出日志
        for name, pixmap in [('front.png', self.front_pixmap), 
                           ('up.png', self.up_pixmap), 
                           ('drop.png', self.drop_pixmap)]:
            if pixmap.isNull():
                print(f"图片 '{name}' 加载失败，将使用默认图标替代")
    
    def load_user_config(self):
        """加载用户配置的宠物样式"""
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    
                    # 这里可以根据配置更新宠物样式
                    # 由于PetCustomizationDialog中已经有默认样式定义
                    # 我们可以直接使用其默认样式
                    selected_style = config.get("selected_style", "default")
                    custom_images = config.get("custom_images", {})
                    
                    # 保存自定义图片路径
                    self.custom_images = custom_images
                    
                    # 如果有自定义图片，加载它们
                    for img_type, path in custom_images.items():
                        if os.path.exists(path):
                            pixmap = QPixmap(path)
                            if not pixmap.isNull():
                                setattr(self, f"{img_type}_pixmap", pixmap)
                                print(f"已加载自定义{img_type}图片: {path}")
                            self.use_emoji = False
        except Exception as e:
            print(f"加载用户配置失败: {e}")
            # 出错时使用emoji
            self.use_emoji = True

        # 初始化拖拽状态变量
        self.dragging = False 
        self.offset = QPoint() 

        # 初始化动画对象 - 用于拖拽时的平滑移动
        self.move_animation = QPropertyAnimation(self, b"pos")
        self.move_animation.setDuration(20)  # 更短的动画持续时间，使拖拽感觉更灵敏
        self.move_animation.setEasingCurve(QEasingCurve.Linear)  # 线性动画更适合拖拽

        # 初始化下落动画对象 - 用于宠物从高处下落到底部
        self.drop_animation = QPropertyAnimation(self, b"pos")
        self.drop_animation.setDuration(1200)  # 调整下落动画时间
        self.drop_animation.setEasingCurve(QEasingCurve.OutBounce)  # 使用弹性曲线使下落更自然

        # 初始化宠物为默认状态（front）
        self.set_pet_state("front")
    
    def set_pet_state(self, state):
        """设置宠物状态并切换对应图片
        
        Args:
            state: 宠物状态，可选值："front", "up", "drop"
        """
        # 加载用户配置的宠物样式
        self.load_user_config()
        
        # 加载配置文件获取所选样式
        selected_emoji_style = "cat"
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    selected_style = config.get("selected_style", "default")
                    if selected_style == "dog":
                        selected_emoji_style = "dog"
                    elif selected_style == "panda":
                        selected_emoji_style = "panda"
        except Exception as e:
            print(f"读取样式配置失败: {e}")
        
        # 检查是否有自定义图片，优先使用自定义图片
        if not self.use_emoji and state in self.custom_images:
            pixmap = getattr(self, f"{state}_pixmap")
            if not pixmap.isNull():
                self.setPixmap(pixmap.scaled(*getattr(self, f"{state}_pixmap_size"), 
                                          Qt.KeepAspectRatio, 
                                          Qt.SmoothTransformation))
                self.resize(self.pixmap().size())
                return
        
        # 根据所选样式和状态设置emoji
        if state == "front":
            if not self.front_pixmap.isNull() and not self.use_emoji:
                self.setPixmap(self.front_pixmap.scaled(*self.front_pixmap_size, 
                                                      Qt.KeepAspectRatio, 
                                                      Qt.SmoothTransformation))
                self.resize(self.pixmap().size())
            else:
                # 根据不同样式设置不同emoji
                if selected_emoji_style == "dog":
                    self.setText("🐶")
                    self.setStyleSheet("font-size: 120px; color: #8b4513;")
                elif selected_emoji_style == "panda":
                    self.setText("🐼")
                    self.setStyleSheet("font-size: 120px; color: #000000;")
                else:  # 默认猫咪
                    self.setText("🐱")
                    self.setStyleSheet("font-size: 120px; color: #ff9900;")
                self.setAlignment(Qt.AlignCenter)
                self.resize(150, 150)
                
        elif state == "up":
            if not self.up_pixmap.isNull() and not self.use_emoji:
                self.setPixmap(self.up_pixmap.scaled(*self.up_pixmap_size, 
                                                   Qt.KeepAspectRatio, 
                                                   Qt.SmoothTransformation))
                self.resize(self.pixmap().size())
            else:
                # 根据不同样式设置不同emoji
                if selected_emoji_style == "dog":
                    self.setText("🐕")
                    self.setStyleSheet("font-size: 130px; color: #8b4513;")
                elif selected_emoji_style == "panda":
                    self.setText("🐼")
                    self.setStyleSheet("font-size: 130px; color: #000000;")
                else:  # 默认猫咪
                    self.setText("😺")
                    self.setStyleSheet("font-size: 130px; color: #ff6600;")
                self.setAlignment(Qt.AlignCenter)
                self.resize(180, 180)
                
        elif state == "drop":
            if not self.drop_pixmap.isNull() and not self.use_emoji:
                self.setPixmap(self.drop_pixmap.scaled(*self.drop_pixmap_size, 
                                                     Qt.KeepAspectRatio, 
                                                     Qt.SmoothTransformation))
                self.resize(self.pixmap().size())
            else:
                self.setText("😹")
                self.setStyleSheet("font-size: 125px; color: #ff3300;")
                self.setAlignment(Qt.AlignCenter)
                self.resize(165, 165)

    def mousePressEvent(self, event): 
        """鼠标按下事件 - 开始拖拽并切换到up状态"""
        if event.button() == Qt.LeftButton: 
            self.dragging = True 
            # 记录鼠标相对于窗口的偏移量
            self.offset = event.globalPos() - self.pos() 
            # 切换到拖拽状态的图片
            self.set_pet_state("up")
            # 确保鼠标事件被接受
            event.accept()

    def mouseMoveEvent(self, event): 
        """鼠标移动事件 - 实现平滑拖拽效果"""
        if self.dragging and event.buttons() == Qt.LeftButton: 
            # 计算新位置
            target_pos = event.globalPos() - self.offset 
            
            # 确保宠物不会被拖出屏幕
            screen = QApplication.desktop().availableGeometry()
            target_pos.setX(max(0, min(target_pos.x(), screen.width() - self.width())))
            target_pos.setY(max(0, min(target_pos.y(), screen.height() - self.height())))
            
            # 平滑移动动画
            if self.move_animation.state() == QPropertyAnimation.Running: 
                self.move_animation.stop() 
            self.move_animation.setStartValue(self.pos()) 
            self.move_animation.setEndValue(target_pos) 
            self.move_animation.start() 
            
            event.accept()

    def mouseReleaseEvent(self, event): 
        """鼠标释放事件 - 结束拖拽并根据位置决定动画"""
        if event.button() == Qt.LeftButton: 
            self.dragging = False 
            
            # 如果宠物在屏幕上半部分，执行下落动画
            if self.parent() and self.pos().y() < self.parent().height() // 2: 
                # 切换到下落状态的图片
                self.set_pet_state("drop")
                
                # 计算落地点（屏幕底部）
                drop_target_y = self.parent().height() - self.height()
                # 保持x坐标不变
                drop_target_pos = QPoint(self.pos().x(), drop_target_y)
                
                # 设置下落动画的关键帧，实现弹跳效果
                self.drop_animation.setStartValue(self.pos())
                # 添加弹性效果的关键帧
                self.drop_animation.setKeyValueAt(0.6, QPoint(self.pos().x(), drop_target_y))
                self.drop_animation.setKeyValueAt(0.8, QPoint(self.pos().x(), drop_target_y - self.height() // 6))
                self.drop_animation.setEndValue(drop_target_pos)
                
                # 连接动画完成信号，以便在动画结束后重置状态
                # 先断开可能存在的连接，避免多次连接导致多次调用
                try:
                    self.drop_animation.disconnect()
                except:
                    pass
                self.drop_animation.finished.connect(self.reset_to_front)
                
                # 开始下落动画
                self.drop_animation.start()
            else: 
                # 如果在屏幕下半部分，直接重置为默认状态
                self.set_pet_state("front")

    def reset_to_front(self): 
        """重置宠物到默认状态（front）"""
        self.set_pet_state("front")

class PetApp(QWidget):
    """桌面宠物主应用窗口类
    
    负责创建和管理整个桌面宠物应用的界面，包括设置窗口属性、
    初始化宠物组件以及处理用户交互。
    """
    def __init__(self):
        """初始化PetApp实例
        
        设置窗口属性并初始化宠物组件
        """
        super().__init__()
        # 一次性完成所有初始化
        self._init_pet_app()
    
    def _init_pet_app(self):
        """初始化桌面宠物应用
        
        设置窗口属性、创建宠物组件并定位到屏幕右下角
        初始化提醒系统
        """
        # 创建宠物组件
        self.pet_widget = PetWidget()
        # 将self引用传递给pet_widget，便于访问
        self.pet_widget.pet_app = self
        
        # 创建提醒系统，将pet_widget作为parent
        self.reminder_system = ReminderSystem(parent=self.pet_widget)
        self.reminder_system.reminder_triggered.connect(self.on_reminder_triggered)
        
        # 设置窗口属性
        self.setWindowOpacity(0.9)  # 设置窗口透明度为90%
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)  # 设置无边框和置顶
        self.setAttribute(Qt.WA_TranslucentBackground)  # 设置背景透明
        self.showFullScreen()  # 显示为全屏窗口
        
        # 计算并设置宠物组件在屏幕右下角的位置
        screen = QApplication.desktop().availableGeometry()
        pet_x = screen.width() - self.pet_widget.width()  # 右对齐
        pet_y = screen.height() - self.pet_widget.height()  # 底部对齐
        self.pet_widget.move(pet_x, pet_y)
        
        print("桌面宠物已初始化并显示")
    
    def on_reminder_triggered(self, content):
        """处理提醒触发事件
        
        当有提醒触发时，改变宠物状态以提醒用户
        
        Args:
            content: 提醒内容
        """
        # 提醒触发时改变宠物状态为up状态，引起用户注意
        self.pet_widget.set_pet_state("up")
        # 可以在这里添加更多自定义行为，如播放音效等
    
    def mousePressEvent(self, event):
        """处理鼠标点击事件
        
        点击窗口空白处显示右键菜单
        """
        # 检查点击位置是否在宠物组件之外
        if not self.pet_widget.geometry().contains(event.pos()):
            # 调用新的右键菜单方法
            self.show_context_menu(event.pos())
    
    def show_context_menu(self, pos):
        """显示右键菜单
        
        创建并显示包含设置提醒、自定义宠物和退出选项的右键菜单
        
        Args:
            pos: 鼠标点击的位置
        """
        # 延迟导入以优化启动性能
        from PyQt5.QtWidgets import QMenu, QAction, QApplication
        menu = QMenu(self)
        set_reminder = menu.addAction("设置提醒")
        customize_pet = menu.addAction("自定义宠物")
        quit_action = menu.addAction("退出")
        
        set_reminder.triggered.connect(self.setup_reminder)
        customize_pet.triggered.connect(self.customize_pet)
        quit_action.triggered.connect(QApplication.instance().quit)
        
        menu.exec_(self.mapToGlobal(pos))
    
    def customize_pet(self):
        """打开宠物自定义对话框"""
        dialog = PetCustomizationDialog(self)
        if dialog.exec_():
            # 应用新的宠物样式
            self.pet_widget.load_user_config()
            self.pet_widget.set_pet_state("front")
            print("宠物样式已更新")
    
    def setup_reminder(self):
        """设置提醒
        
        调用提醒系统的setup_reminder方法
        """
        self.reminder_system.setup_reminder()
    
    def show_reminder_dialog(self):
        """显示提醒设置对话框"""
        self.reminder_system.setup_reminder()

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
        traceback.print_exc()
        # 等待用户输入以查看错误信息
        input("\n按Enter键退出...")
        sys.exit(1)