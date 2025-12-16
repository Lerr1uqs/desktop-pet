#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基础窗口示例 - 展示 QMainWindow 的基本用法
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt


class BasicWindow(QMainWindow):
    """基础窗口示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('基础窗口示例')
        self.setGeometry(300, 300, 400, 300)  # x, y, width, height
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局和标签
        layout = QVBoxLayout()
        label = QLabel('这是一个基础的 QMainWindow 示例\n窗口可以有标题栏、菜单栏、工具栏等')
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        
        central_widget.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = BasicWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()