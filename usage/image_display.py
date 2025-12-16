#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图像显示和动画示例 - 展示如何在窗口中显示图像和制作简单动画
"""
import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
from PyQt5.QtGui import QPixmap, QPainter
from PyQt5.QtCore import Qt


class ImageDisplayWindow(QMainWindow):
    """图像显示和动画示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('图像显示和动画示例')
        self.setGeometry(300, 300, 500, 400)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局
        layout = QVBoxLayout()
        
        # 创建标签用于显示图像
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.image_label)
        
        # 添加按钮来更改显示的图像
        button_layout = QVBoxLayout()
        
        load_btn = QPushButton("加载示例图像")
        load_btn.clicked.connect(self.load_image)
        button_layout.addWidget(load_btn)
        
        clear_btn = QPushButton("清空图像")
        clear_btn.clicked.connect(self.clear_image)
        button_layout.addWidget(clear_btn)
        
        layout.addLayout(button_layout)
        
        self.info_label = QLabel('点击"加载示例图像"按钮来显示图像')
        layout.addWidget(self.info_label)
        
        central_widget.setLayout(layout)
        
        # 如果可能，尝试显示一个简单的示例图像
        self.show_placeholder_image()
    
    def show_placeholder_image(self):
        """显示占位图像"""
        # 创建一个简单的彩色矩形作为占位符
        pixmap = self.create_placeholder_pixmap(200, 200)
        self.image_label.setPixmap(pixmap)
        self.info_label.setText('显示了占位图像 - 实际应用中这里会显示真实的图片')
    
    def create_placeholder_pixmap(self, width, height):
        """创建一个占位图像"""
        pixmap = QPixmap(width, height)
        pixmap.fill(Qt.transparent)  # 透明背景
        
        painter = QPainter(pixmap)
        painter.setBrush(Qt.blue)
        painter.drawRect(0, 0, width, height)
        painter.setPen(Qt.white)
        painter.drawText(pixmap.rect(), Qt.AlignCenter, f'{width}x{height}')
        painter.end()
        
        return pixmap
    
    def load_image(self):
        """加载图像示例"""
        # 尝试创建一个更复杂的图像来模拟加载效果
        pixmap = self.create_example_animated_pixmap()
        self.image_label.setPixmap(pixmap)
        self.info_label.setText('这是示例图像显示效果 - 在实际应用中可加载真实的图像文件')
    
    def create_example_animated_pixmap(self):
        """创建一个示例图像"""
        pixmap = QPixmap(200, 200)
        pixmap.fill(Qt.lightGray)
        
        painter = QPainter(pixmap)
        painter.setBrush(Qt.red)
        painter.drawEllipse(50, 50, 100, 100)  # 画一个红色圆圈
        painter.setPen(Qt.black)
        painter.drawText(pixmap.rect(), Qt.AlignCenter, '示例图像')
        painter.end()
        
        return pixmap
    
    def clear_image(self):
        """清空图像"""
        self.image_label.clear()
        self.info_label.setText('图像已被清除')


def main():
    app = QApplication(sys.argv)
    window = ImageDisplayWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()