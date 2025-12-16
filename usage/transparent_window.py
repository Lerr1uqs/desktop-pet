#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
透明窗口示例 - 展示如何创建透明背景的窗口
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt


class TransparentWindow(QMainWindow):
    """透明窗口示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('透明窗口示例')
        self.setGeometry(300, 300, 400, 200)
        
        # 设置窗口为透明背景
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # 设置窗口标志，这里暂时保留边框以便观察效果
        # 实际使用中通常会结合 FramelessWindowHint 使用
        # self.setWindowFlags(Qt.FramelessWindowHint)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局和标签
        layout = QVBoxLayout()
        label = QLabel('这是一个透明背景的窗口示例\n背景已经设置为透明，可以看到后面的窗口')
        label.setStyleSheet("background-color: rgba(255, 255, 255, 150);")  # 半透明白色背景
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        
        central_widget.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = TransparentWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()