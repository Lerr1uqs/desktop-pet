#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统托盘示例 - 展示如何在系统托盘中放置图标和菜单
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QSystemTrayIcon, QMenu, QAction, QMessageBox
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import Qt


class TrayIconWindow(QMainWindow):
    """系统托盘示例类"""
    
    def __init__(self):
        super().__init__()
        self.initUI()
        self.setup_system_tray()
    
    def initUI(self):
        # 设置窗口标题和大小
        self.setWindowTitle('系统托盘示例')
        self.setGeometry(300, 300, 400, 200)
        
        # 添加提示信息
        from PyQt5.QtWidgets import QLabel, QVBoxLayout, QWidget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        label = QLabel('此应用程序在系统托盘中有图标\n请查看屏幕右下角的系统托盘区域')
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        central_widget.setLayout(layout)
    
    def setup_system_tray(self):
        """设置系统托盘"""
        # 创建系统托盘图标
        self.tray_icon = QSystemTrayIcon(self)
        
        # 创建一个简单的图标（实际应用中应该使用具体的图标文件）
        pixmap = QPixmap(32, 32)
        pixmap.fill(Qt.blue)
        icon = QIcon(pixmap)
        self.tray_icon.setIcon(icon)
        
        # 设置系统托盘提示文本
        self.tray_icon.setToolTip('桌面宠物示例')
        
        # 创建右键菜单
        tray_menu = QMenu()
        
        # 添加菜单项
        show_action = QAction('显示主窗口', self)
        show_action.triggered.connect(self.show_window)
        tray_menu.addAction(show_action)
        
        hide_action = QAction('隐藏主窗口', self)
        hide_action.triggered.connect(self.hide_window)
        tray_menu.addAction(hide_action)
        
        quit_action = QAction('退出', self)
        quit_action.triggered.connect(self.quit_app)
        tray_menu.addAction(quit_action)
        
        # 将菜单分配给系统托盘图标
        self.tray_icon.setContextMenu(tray_menu)
        
        # 双击系统托盘图标时显示主窗口
        self.tray_icon.activated.connect(self.tray_icon_activated)
        
        # 显示系统托盘图标
        self.tray_icon.show()
    
    def tray_icon_activated(self, reason):
        """处理系统托盘图标激活事件"""
        if reason == QSystemTrayIcon.DoubleClick:
            self.show_window()
    
    def show_window(self):
        """显示主窗口"""
        self.showNormal()
        self.activateWindow()
    
    def hide_window(self):
        """隐藏主窗口"""
        self.hide()
    
    def quit_app(self):
        """退出应用程序"""
        QApplication.quit()


def main():
    app = QApplication(sys.argv)
    
    # 启用高DPI缩放
    app.setAttribute(Qt.AA_UseHighDpiPixmaps)
    
    window = TrayIconWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()