#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标事件处理示例 - 展示如何处理鼠标的各种操作
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
from PyQt5.QtCore import Qt


class MouseEventWindow(QMainWindow):
    """鼠标事件处理示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
        self.last_pos = None  # 用于拖拽
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('鼠标事件处理示例')
        self.setGeometry(300, 300, 400, 300)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局和控件
        layout = QVBoxLayout()
        
        self.label = QLabel('点击、拖拽、双击或右键点击窗口查看不同的鼠标事件效果\n\n'
                           '左键点击：改变颜色\n'
                           '左键双击：最大化/还原\n'
                           '右键单击：显示坐标\n'
                           '左键拖拽：移动窗口')
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)
        
        # 添加一个按钮来演示事件发送者
        button = QPushButton("点击按钮查看事件源")
        button.clicked.connect(self.on_button_click)
        layout.addWidget(button)
        
        central_widget.setLayout(layout)
    
    def mousePressEvent(self, event):
        """处理鼠标按下事件"""
        if event.button() == Qt.LeftButton:
            self.label.setText(f'左键按下，位置: ({event.x()}, {event.y()})')
            self.last_pos = event.globalPos()
            # 改变窗口背景色
            self.setStyleSheet("background-color: lightcoral;")
        elif event.button() == Qt.RightButton:
            self.label.setText(f'右键按下，全局位置: ({event.globalX()}, {event.globalY()})')
        elif event.button() == Qt.MiddleButton:
            self.label.setText('中键按下')
    
    def mouseReleaseEvent(self, event):
        """处理鼠标释放事件"""
        if event.button() == Qt.LeftButton:
            self.label.setText('左键释放')
            self.setStyleSheet("")  # 恢复默认样式
    
    def mouseMoveEvent(self, event):
        """处理鼠标移动事件（仅在鼠标按键被按下时触发）"""
        if event.buttons() == Qt.LeftButton and self.last_pos:
            # 计算移动距离
            delta = event.globalPos() - self.last_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.last_pos = event.globalPos()
    
    def mouseDoubleClickEvent(self, event):
        """处理鼠标双击事件"""
        if event.button() == Qt.LeftButton:
            if self.isMaximized():
                self.showNormal()
                self.label.setText('窗口已恢复正常大小')
            else:
                self.showMaximized()
                self.label.setText('窗口已最大化')
    
    def contextMenuEvent(self, event):
        """处理右键菜单事件"""
        self.label.setText(f'右键菜单事件，位置: ({event.x()}, {event.y()})')
    
    def on_button_click(self):
        """处理按钮点击事件，展示sender()方法"""
        sender = self.sender()
        self.label.setText(f'按钮"{sender.text()}"被点击')


def main():
    app = QApplication(sys.argv)
    window = MouseEventWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()