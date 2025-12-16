#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定时器动画示例 - 展示如何使用QTimer制作动画效果
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QColor, QPalette


class TimerAnimationWindow(QMainWindow):
    """定时器动画示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
        self.setup_animation()
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('定时器动画示例')
        self.setGeometry(300, 300, 400, 300)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局和控件
        layout = QVBoxLayout()
        
        # 创建显示动画效果的标签
        self.animated_label = QLabel('动画示例')
        self.animated_label.setAlignment(Qt.AlignCenter)
        self.animated_label.setStyleSheet(
            "background-color: lightgray;"
            "border: 1px solid black;"
            "font-size: 18px;"
            "padding: 20px;"
        )
        layout.addWidget(self.animated_label)
        
        # 控制按钮
        self.start_btn = QPushButton('开始颜色动画')
        self.start_btn.clicked.connect(self.start_color_animation)
        layout.addWidget(self.start_btn)
        
        self.stop_btn = QPushButton('停止动画')
        self.stop_btn.clicked.connect(self.stop_animation)
        layout.addWidget(self.stop_btn)
        
        # 添加一个计数器演示
        self.counter_label = QLabel('计数器: 0')
        layout.addWidget(self.counter_label)
        
        self.counter_start_btn = QPushButton('开始计数')
        self.counter_start_btn.clicked.connect(self.start_counter)
        layout.addWidget(self.counter_start_btn)
        
        self.counter_stop_btn = QPushButton('停止计数')
        self.counter_stop_btn.clicked.connect(self.stop_counter)
        layout.addWidget(self.counter_stop_btn)
        
        central_widget.setLayout(layout)
    
    def setup_animation(self):
        """设置定时器动画"""
        # 颜色变化动画定时器
        self.color_timer = QTimer(self)
        self.color_timer.timeout.connect(self.animate_color)
        
        # 计数器定时器
        self.counter_timer = QTimer(self)
        self.counter_timer.timeout.connect(self.update_counter)
        self.counter = 0
        
        # 其他变量
        self.animation_step = 0
        self.max_steps = 50
    
    def animate_color(self):
        """颜色动画函数"""
        # 计算颜色值
        r = (self.animation_step * 5) % 255
        g = (self.animation_step * 10) % 255
        b = (self.animation_step * 15) % 255
        
        # 设置新的背景色
        color = QColor(r, g, b)
        palette = self.animated_label.palette()
        palette.setColor(QPalette.Background, color)
        self.animated_label.setPalette(palette)
        self.animated_label.setAutoFillBackground(True)
        
        # 更新步骤
        self.animation_step += 1
        if self.animation_step >= self.max_steps:
            self.animation_step = 0  # 重置步数，实现循环
    
    def start_color_animation(self):
        """开始颜色动画"""
        self.color_timer.start(100)  # 每100毫秒触发一次
    
    def stop_animation(self):
        """停止所有动画"""
        self.color_timer.stop()
        self.counter_timer.stop()
        # 重置标签样式
        self.animated_label.setStyleSheet(
            "background-color: lightgray;"
            "border: 1px solid black;"
            "font-size: 18px;"
            "padding: 20px;"
        )
    
    def update_counter(self):
        """更新计数器"""
        self.counter += 1
        self.counter_label.setText(f'计数器: {self.counter}')
    
    def start_counter(self):
        """开始计数"""
        self.counter = 0  # 重置计数
        self.counter_timer.start(500)  # 每500毫秒更新一次
    
    def stop_counter(self):
        """停止计数"""
        self.counter_timer.stop()
        self.counter_label.setText(f'计数器已停止，最终值: {self.counter}')


def main():
    app = QApplication(sys.argv)
    window = TimerAnimationWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()