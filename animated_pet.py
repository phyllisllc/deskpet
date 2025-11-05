#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Animated Desktop Pet Application
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
import os
import random

class AnimatedPet(QWidget):
    def __init__(self):
        super().__init__()
        print("Initializing animated desktop pet...")
        
        # Window properties
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Initialize variables
        self.drag_position = QPoint()
        self.is_moving = False
        
        # Create pet label
        self.pet_label = QLabel(self)
        
        # Load default pet (emoji as fallback)
        self.load_default_pet()
        
        # Set window size
        self.resize(100, 100)
        
        # Center on screen
        self.move_to_center()
        
        print("Desktop pet initialized and displayed")
        self.show()
        
        # Start animation timer
        self.start_random_animations()
    
    def load_default_pet(self):
        """Load default pet image or use emoji fallback"""
        # Using emoji as fallback
        self.pet_label.setText("🐱")
        self.pet_label.setFont(QFont("SimHei", 48))
        self.pet_label.setAlignment(Qt.AlignCenter)
        self.pet_label.resize(100, 100)
    
    def move_to_center(self):
        """Move window to center of screen"""
        screen_geo = QApplication.desktop().availableGeometry()
        x = (screen_geo.width() - self.width()) // 2
        y = (screen_geo.height() - self.height()) // 2
        self.move(x, y)
    
    def start_random_animations(self):
        """Start random animation timer"""
        from PyQt5.QtCore import QTimer
        
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.perform_random_animation)
        self.animation_timer.start(3000)  # Trigger every 3 seconds
    
    def perform_random_animation(self):
        """Perform a random animation"""
        animations = [
            self.move_animation,
            self.bounce_animation,
            self.wiggle_animation
        ]
        
        # 30% chance to perform animation
        if random.random() < 0.3:
            random.choice(animations)()
    
    def move_animation(self):
        """Move pet to random position with animation"""
        screen_geo = QApplication.desktop().availableGeometry()
        
        # Generate random position
        max_x = screen_geo.width() - self.width()
        max_y = screen_geo.height() - self.height()
        
        new_x = random.randint(0, max_x)
        new_y = random.randint(0, max_y)
        
        # Create animation
        animation = QPropertyAnimation(self, b"geometry")
        animation.setDuration(2000)
        animation.setStartValue(self.geometry())
        animation.setEndValue(self.geometry().translated(new_x - self.x(), new_y - self.y()))
        animation.setEasingCurve(QEasingCurve.OutCubic)
        animation.start()
    
    def bounce_animation(self):
        """Bounce animation effect"""
        # Save original position
        original_y = self.y()
        
        # Create animation
        animation = QPropertyAnimation(self, b"pos")
        animation.setDuration(1000)
        animation.setKeyValueAt(0, QPoint(self.x(), original_y))
        animation.setKeyValueAt(0.5, QPoint(self.x(), original_y - 30))
        animation.setKeyValueAt(1, QPoint(self.x(), original_y))
        animation.setEasingCurve(QEasingCurve.OutBounce)
        animation.start()
    
    def wiggle_animation(self):
        """Wiggle animation effect"""
        # Original text
        original_text = self.pet_label.text()
        
        # Wiggle sequence
        def change_text(new_text, delay):
            from PyQt5.QtCore import QTimer
            QTimer.singleShot(delay, lambda: self.pet_label.setText(new_text))
        
        # Execute wiggle sequence
        change_text("😸", 100)
        change_text("😹", 200)
        change_text("😻", 300)
        change_text("😽", 400)
        change_text(original_text, 500)
    
    def mousePressEvent(self, event):
        """Mouse press event for dragging"""
        if event.button() == Qt.LeftButton:
            self.is_moving = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Mouse move event for dragging"""
        if self.is_moving and event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
    
    def mouseReleaseEvent(self, event):
        """Mouse release event to stop dragging"""
        self.is_moving = False

if __name__ == "__main__":
    print("Starting animated desktop pet application...")
    app = QApplication(sys.argv)
    print("PyQt5 application created successfully")
    pet = AnimatedPet()
    print("Desktop pet created, running...")
    sys.exit(app.exec_())