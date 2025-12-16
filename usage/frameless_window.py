#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
无边框窗口示例 - 展示如何创建没有标题栏的窗口
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt


class FramelessWindow(QMainWindow):
    """无边框窗口示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # 设置窗口标题（虽然看不到标题栏，但仍然有用）
        self.setWindowTitle('无边框窗口示例')
        self.setGeometry(300, 300, 400, 200)
        
        # 设置无边框窗口
        self.setWindowFlags(Qt.FramelessWindowHint)
        
        # 设置窗口样式
        self.setStyleSheet("""
            QMainWindow {
                background-color: lightblue;
                border: 2px solid darkblue;
                border-radius: 10px;
            }
        """)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局和标签
        layout = QVBoxLayout()
        label = QLabel('这是一个无边框窗口示例\n窗口没有标题栏和边框，完全自定义外观')
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        
        central_widget.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = FramelessWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()