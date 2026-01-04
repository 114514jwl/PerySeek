import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QPixmap, QPainter, QColor, QBrush, QMouseEvent

class SimplePet(QWidget):
    def __init__(self):
        super().__init__()
        
        # 基本设置
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint |
                           Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(100, 100)
        
        # 移动到屏幕右下角
        screen = QApplication.primaryScreen().availableGeometry()
        self.move(screen.width() - 150, screen.height() - 150)
        
        # 创建宠物标签
        self.pet_label = QLabel(self)
        self.pet_label.setFixedSize(100, 100)
        
        # 绘制简单宠物
        self.draw_pet()
        
        # 拖拽相关变量
        self.dragging = False
        self.drag_position = QPoint()
        
        # 右键菜单
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self.show_menu)
        
        # 简单动画计时器
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.blink)
        self.timer.start(2000)  # 每2秒眨眼一次
        
    def draw_pet(self):
        pixmap = QPixmap(100, 100)
        pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # 绘制黄色圆形身体
        painter.setBrush(QBrush(QColor(255, 200, 100)))
        painter.drawEllipse(10, 10, 80, 80)
        
        # 绘制眼睛
        painter.setBrush(QBrush(Qt.GlobalColor.black))
        painter.drawEllipse(30, 35, 15, 15)
        painter.drawEllipse(55, 35, 15, 15)
        
        # 绘制微笑嘴巴
        painter.setBrush(QBrush(Qt.GlobalColor.black))
        painter.drawArc(30, 50, 40, 30, 0, -180 * 16)
        
        painter.end()
        self.pet_label.setPixmap(pixmap)
        
    def blink(self):
        # 简单的眨眼动画
        pixmap = QPixmap(100, 100)
        pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # 身体
        painter.setBrush(QBrush(QColor(255, 200, 100)))
        painter.drawEllipse(10, 10, 80, 80)
        
        # 闭眼
        painter.setBrush(QBrush(Qt.GlobalColor.black))
        painter.drawEllipse(30, 40, 15, 5)
        painter.drawEllipse(55, 40, 15, 5)
        
        # 微笑
        painter.drawArc(30, 50, 40, 30, 0, -180 * 16)
        
        painter.end()
        self.pet_label.setPixmap(pixmap)
        
        # 0.1秒后恢复睁眼
        QTimer.singleShot(100, self.draw_pet)
        
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = True
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            
    def mouseMoveEvent(self, event):
        if self.dragging and event.buttons() == Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            
    def mouseReleaseEvent(self, event):
        self.dragging = False
        
    def mouseDoubleClickEvent(self, event):
        # 双击时改变颜色
        self.change_color()
        
    def change_color(self):
        # 随机改变宠物颜色
        pixmap = QPixmap(100, 100)
        pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # 随机颜色
        color = QColor(
            random.randint(100, 255),
            random.randint(100, 255),
            random.randint(100, 255)
        )
        
        painter.setBrush(QBrush(color))
        painter.drawEllipse(10, 10, 80, 80)
        
        # 眼睛和嘴巴
        painter.setBrush(QBrush(Qt.GlobalColor.black))
        painter.drawEllipse(30, 35, 15, 15)
        painter.drawEllipse(55, 35, 15, 15)
        painter.drawArc(30, 50, 40, 30, 0, -180 * 16)
        
        painter.end()
        self.pet_label.setPixmap(pixmap)
        
    def show_menu(self, position):
        menu = QMenu(self)
        exit_action = menu.addAction("退出")
        exit_action.triggered.connect(self.close)
        menu.exec(self.mapToGlobal(position))

def main():
    app = QApplication(sys.argv)
    pet = SimplePet()
    pet.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()