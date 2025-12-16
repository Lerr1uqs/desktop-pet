# PyQt 学习示例

这个目录包含了一系列 PyQt 接口的最小化示例，帮助您逐步学习桌面宠物项目中使用的关键技术。

## 示例列表

### 1. basic_window.py - 基础窗口示例
展示 QMainWindow 的基本用法，包括窗口标题、大小设置和基本布局。

运行命令：
```bash
python basic_window.py
```

### 2. transparent_window.py - 透明窗口示例
展示如何创建透明背景窗口，使用 `setAttribute(Qt.WA_TranslucentBackground)`。

运行命令：
```bash
python transparent_window.py
```

### 3. frameless_window.py - 无边框窗口示例
展示如何创建没有标题栏和边框的窗口，使用 `setWindowFlags(Qt.FramelessWindowHint)`。

运行命令：
```bash
python frameless_window.py
```

### 4. mouse_events.py - 鼠标事件处理示例
展示如何处理各种鼠标事件，包括点击、双击、拖拽和右键菜单。

运行命令：
```bash
python mouse_events.py
```

### 5. image_display.py - 图像显示和动画示例
展示如何在窗口中显示图像和进行基本的图像处理。

运行命令：
```bash
python image_display.py
```

### 6. system_tray.py - 系统托盘示例
展示如何在系统托盘中添加图标和右键菜单。

运行命令：
```bash
python system_tray.py
```

### 7. timer_animation.py - 定时器动画示例
展示如何使用 QTimer 实现动画效果，包括颜色变换和计数器。

运行命令：
```bash
python timer_animation.py
```

## 学习顺序建议

1. 从 `basic_window.py` 开始了解 PyQt 基础
2. 学习 `frameless_window.py` 和 `transparent_window.py` 了解窗口定制
3. 掌握 `mouse_events.py` 学会处理用户交互
4. 学习 `image_display.py` 了解图像处理
5. 查看 `timer_animation.py` 了解动画原理
6. 最后参考 `system_tray.py` 了解系统集成

这些示例涵盖了桌面宠物项目中的核心技术，可以帮助您理解其工作原理并应用于自己的项目中。