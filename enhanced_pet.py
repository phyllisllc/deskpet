#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enhanced Animated Desktop Pet Application
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
import os
import random

class EnhancedPet(QWidget):
    def __init__(self):
        super().__init__()
        print("Initializing enhanced desktop pet...")
        
        # Window properties
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Initialize variables
        self.drag_position = QPoint()
        self.is_moving = False
        self.emotions = ["🐱", "😺", "😸", "😹", "😻", "😽"]
        self.current_emotion_index = 0
        
        # Create pet label
        self.pet_label = QLabel(self)
        
        # Load default pet
        self.load_default_pet()
        
        # Set window size
        self.resize(100, 100)
        
        # Center on screen
        self.move_to_center()
        
        print("Enhanced desktop pet initialized and displayed")
        self.show()
        
        # Start animation timers
        self.start_timers()
    
    def load_default_pet(self):
        """Load default pet with emoji"""
        self.pet_label.setText(self.emotions[self.current_emotion_index])
        self.pet_label.setFont(QFont("SimHei", 48))
        self.pet_label.setAlignment(Qt.AlignCenter)
        self.pet_label.resize(100, 100)
    
    def move_to_center(self):
        """Move window to center of screen"""
        screen_geo = QApplication.desktop().availableGeometry()
        x = (screen_geo.width() - self.width()) // 2
        y = (screen_geo.height() - self.height()) // 2
        self.move(x, y)
    
    def start_timers(self):
        """Start all animation timers"""
        from PyQt5.QtCore import QTimer
        
        # Random movement animation
        self.move_timer = QTimer(self)
        self.move_timer.timeout.connect(self.perform_random_move)
        self.move_timer.start(5000)  # Every 5 seconds
        
        # Emotion change animation
        self.emotion_timer = QTimer(self)
        self.emotion_timer.timeout.connect(self.change_emotion)
        self.emotion_timer.start(3000)  # Every 3 seconds
        
        # Bounce animation
        self.bounce_timer = QTimer(self)
        self.bounce_timer.timeout.connect(self.trigger_bounce)
        self.bounce_timer.start(10000)  # Every 10 seconds
    
    def perform_random_move(self):
        """Random movement animation"""
        if random.random() < 0.5:  # 50% chance to move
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
    
    def change_emotion(self):
        """Change pet emotion"""
        if random.random() < 0.4:  # 40% chance to change emotion
            self.current_emotion_index = random.randint(0, len(self.emotions) - 1)
            self.pet_label.setText(self.emotions[self.current_emotion_index])
    
    def trigger_bounce(self):
        """Trigger bounce animation"""
        if random.random() < 0.3:  # 30% chance to bounce
            self.bounce_animation()
    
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
    
    def mousePressEvent(self, event):
        """Mouse press event - interact with pet"""
        if event.button() == Qt.LeftButton:
            self.is_moving = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
        elif event.button() == Qt.RightButton:
            # Right click for interaction
            self.interact_with_pet()
    
    def interact_with_pet(self):
        """Interact with pet when right clicked"""
        interactions = [
            self.jump_animation,
            self.wiggle_animation,
            self.happy_emotion
        ]
        random.choice(interactions)()
    
    def jump_animation(self):
        """Jump animation"""
        original_y = self.y()
        
        animation = QPropertyAnimation(self, b"pos")
        animation.setDuration(1200)
        animation.setKeyValueAt(0, QPoint(self.x(), original_y))
        animation.setKeyValueAt(0.3, QPoint(self.x(), original_y - 50))
        animation.setKeyValueAt(0.6, QPoint(self.x(), original_y - 30))
        animation.setKeyValueAt(1, QPoint(self.x(), original_y))
        animation.setEasingCurve(QEasingCurve.OutQuad)
        animation.start()
    
    def wiggle_animation(self):
        """Wiggle animation with emotion changes"""
        sequence = ["😸", "😹", "😻", "😽", self.emotions[self.current_emotion_index]]
        
        from PyQt5.QtCore import QTimer
        for i, emotion in enumerate(sequence):
            QTimer.singleShot(i * 100, lambda e=emotion: self.pet_label.setText(e))
    
    def happy_emotion(self):
        """Show happy emotion"""
        self.pet_label.setText("😻")
        
        from PyQt5.QtCore import QTimer
        QTimer.singleShot(2000, lambda: self.pet_label.setText(self.emotions[self.current_emotion_index]))
    
    def mouseMoveEvent(self, event):
        """Mouse move event for dragging"""
        if self.is_moving and event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
    
    def mouseReleaseEvent(self, event):
        """Mouse release event to stop dragging"""
        self.is_moving = False

if __name__ == "__main__":
    print("Starting enhanced animated desktop pet application...")
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # Keep app running even if window is hidden
    print("PyQt5 application created successfully")
    pet = EnhancedPet()
    print("Enhanced desktop pet created, running continuously...")
    print("Interaction tips:")
    print("- Left click and drag to move the pet")
    print("- Right click to interact with the pet")
    sys.exit(app.exec_())