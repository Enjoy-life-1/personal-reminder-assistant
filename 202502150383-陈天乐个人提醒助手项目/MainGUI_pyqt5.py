# Personal_Itinerary_assistant/MainGUI.py (PyQt5版本)
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QLineEdit, QTableWidget, QTableWidgetItem,
                             QTextEdit, QDialog, QFormLayout, QComboBox, QSpinBox, QListWidget,
                             QMessageBox, QInputDialog, QRadioButton, QButtonGroup, QFrame,
                             QGroupBox, QStatusBar, QHeaderView, QAbstractItemView)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from datetime import datetime
from CalendarService import CalendarService
from DatabaseService import DatabaseService
from Event import Event
from Reminder import Reminder
from Appointment import Appointment


class StyleManager:
    """样式管理器，使用QSS样式表"""
    
    # 颜色主题定义
    COLORS = {
        'primary': '#3498db',
        'primary_dark': '#2980b9',
        'secondary': '#2c3e50',
        'background': '#f5f5f5',
        'surface': '#ffffff',
        'text': '#2c3e50',
        'text_light': '#7f8c8d',
        'accent': '#27ae60',
        'border': '#e0e0e0',
        'hover': '#ecf0f1',
        'selected': '#3498db',
        'alt_row': '#f9f9f9',
    }
    
    @staticmethod
    def get_stylesheet():
        """返回QSS样式表"""
        colors = StyleManager.COLORS
        return f"""
        QMainWindow {{
            background-color: {colors['background']};
        }}
        
        QPushButton {{
            background-color: {colors['primary']};
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 4px;
            font-size: 9pt;
        }}
        
        QPushButton:hover {{
            background-color: {colors['primary_dark']};
        }}
        
        QPushButton:pressed {{
            background-color: {colors['primary_dark']};
        }}
        
        QToolButton {{
            background-color: {colors['surface']};
            color: {colors['text']};
            border: 1px solid {colors['border']};
            padding: 6px 12px;
            border-radius: 4px;
        }}
        
        QToolButton:hover {{
            background-color: {colors['hover']};
        }}
        
        QLineEdit {{
            background-color: {colors['surface']};
            color: {colors['text']};
            border: 1px solid {colors['border']};
            padding: 5px;
            border-radius: 3px;
        }}
        
        QLineEdit:focus {{
            border: 2px solid {colors['primary']};
        }}
        
        QTableWidget {{
            background-color: {colors['surface']};
            color: {colors['text']};
            border: 1px solid {colors['border']};
            gridline-color: {colors['border']};
        }}
        
        QTableWidget::item {{
            padding: 5px;
        }}
        
        QTableWidget::item:selected {{
            background-color: {colors['selected']};
            color: white;
        }}
        
        QHeaderView::section {{
            background-color: {colors['secondary']};
            color: white;
            padding: 8px;
            border: none;
            font-weight: bold;
        }}
        
        QTextEdit {{
            background-color: {colors['surface']};
            color: {colors['text']};
            border: 1px solid {colors['border']};
            border-radius: 3px;
        }}
        
        QGroupBox {{
            font-weight: bold;
            border: 1px solid {colors['border']};
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }}
        
        QStatusBar {{
            background-color: {colors['border']};
            color: {colors['text']};
        }}
        
        QRadioButton {{
            color: {colors['text']};
            spacing: 5px;
        }}
        
        QLabel {{
            color: {colors['text']};
        }}
        """


class EventDialog(QDialog):
    """添加/编辑事件的对话框"""
    
    def __init__(self, parent=None, event=None, calendar_service=None):
        super().__init__(parent)
        self.event = event
        self.calendar_service = calendar_service
        self.result = None
        
        self.setWindowTitle("添加事件" if event is None else "编辑事件")
        self.setModal(True)
        self.resize(520, 680)
        
        self.create_widgets()
        if event:
            self.load_event_data()
    
    def create_widgets(self):
        """创建对话框控件"""
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        # 事件类型
        self.event_type = QComboBox()
        self.event_type.addItems(["Event", "Reminder", "Appointment"])
        self.event_type.currentIndexChanged.connect(self.on_type_change)
        form_layout.addRow("事件类型:", self.event_type)
        
        # 标题
        self.title_entry = QLineEdit()
        form_layout.addRow("标题:*", self.title_entry)
        
        # 日期
        date_layout = QHBoxLayout()
        self.date_entry = QLineEdit()
        today_btn = QPushButton("今天")
        today_btn.clicked.connect(self.set_today)
        date_layout.addWidget(self.date_entry)
        date_layout.addWidget(today_btn)
        form_layout.addRow("日期 (YYYY-MM-DD):*", date_layout)
        
        # 时间
        self.time_entry = QLineEdit()
        form_layout.addRow("时间 (HH:MM):*", self.time_entry)
        
        # 提醒时间（仅Reminder）
        self.reminder_frame = QWidget()
        reminder_layout = QHBoxLayout()
        self.reminder_entry = QSpinBox()
        self.reminder_entry.setRange(0, 1440)
        self.reminder_entry.setValue(15)
        reminder_layout.addWidget(QLabel("提前提醒（分钟）:"))
        reminder_layout.addWidget(self.reminder_entry)
        self.reminder_frame.setLayout(reminder_layout)
        self.reminder_frame.hide()
        form_layout.addRow(self.reminder_frame)
        
        # 地点和参与者（仅Appointment）
        self.appointment_frame = QWidget()
        appointment_layout = QVBoxLayout()
        
        location_layout = QHBoxLayout()
        location_layout.addWidget(QLabel("地点:*"))
        self.location_entry = QLineEdit()
        location_layout.addWidget(self.location_entry)
        appointment_layout.addLayout(location_layout)
        
        participants_layout = QHBoxLayout()
        participants_left = QVBoxLayout()
        participants_left.addWidget(QLabel("参与者:"))
        self.participants_listbox = QListWidget()
        self.participants_listbox.setMaximumHeight(100)
        participants_left.addWidget(self.participants_listbox)
        
        participants_right = QVBoxLayout()
        self.add_participant_entry = QLineEdit()
        add_btn = QPushButton("添加")
        add_btn.clicked.connect(self.add_participant)
        remove_btn = QPushButton("删除选中")
        remove_btn.clicked.connect(self.remove_participant)
        participants_right.addWidget(self.add_participant_entry)
        participants_right.addWidget(add_btn)
        participants_right.addWidget(remove_btn)
        
        participants_layout.addLayout(participants_left)
        participants_layout.addLayout(participants_right)
        appointment_layout.addLayout(participants_layout)
        
        self.appointment_frame.setLayout(appointment_layout)
        self.appointment_frame.hide()
        form_layout.addRow(self.appointment_frame)
        
        # 标签
        self.tags_entry = QLineEdit()
        form_layout.addRow("标签:", self.tags_entry)
        form_layout.addRow("", QLabel("(用逗号分隔)"))
        
        # 分类
        self.category_entry = QLineEdit()
        form_layout.addRow("分类:", self.category_entry)
        
        layout.addLayout(form_layout)
        
        # 按钮
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("✓ 确定")
        ok_btn.clicked.connect(self.save_event)
        cancel_btn = QPushButton("✗ 取消")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(ok_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def on_type_change(self):
        """当事件类型改变时"""
        event_type = self.event_type.currentText()
        if event_type == "Reminder":
            self.reminder_frame.show()
            self.appointment_frame.hide()
        elif event_type == "Appointment":
            self.appointment_frame.show()
            self.reminder_frame.hide()
        else:
            self.reminder_frame.hide()
            self.appointment_frame.hide()
    
    def set_today(self):
        """设置日期为今天"""
        self.date_entry.setText(datetime.now().strftime("%Y-%m-%d"))
    
    def add_participant(self):
        """添加参与者"""
        participant = self.add_participant_entry.text().strip()
        if participant:
            self.participants_listbox.addItem(participant)
            self.add_participant_entry.clear()
    
    def remove_participant(self):
        """删除选中的参与者"""
        current_item = self.participants_listbox.currentItem()
        if current_item:
            self.participants_listbox.takeItem(self.participants_listbox.row(current_item))
    
    def load_event_data(self):
        """加载现有事件数据"""
        if isinstance(self.event, Reminder):
            self.event_type.setCurrentText("Reminder")
            self.reminder_entry.setValue(self.event.get_reminder_minutes())
        elif isinstance(self.event, Appointment):
            self.event_type.setCurrentText("Appointment")
            self.location_entry.setText(self.event.get_location())
            for p in self.event.get_participants():
                self.participants_listbox.addItem(p)
        else:
            self.event_type.setCurrentText("Event")
        
        self.title_entry.setText(self.event.get_title())
        self.date_entry.setText(self.event.get_date())
        self.time_entry.setText(self.event.get_time())
        
        tags = self.event.get_tags()
        if tags:
            self.tags_entry.setText(", ".join(tags))
        category = self.event.get_category()
        if category:
            self.category_entry.setText(category)
        
        self.on_type_change()
    
    def validate_input(self):
        """验证输入"""
        if not self.title_entry.text().strip():
            QMessageBox.critical(self, "错误", "标题不能为空")
            return False
        
        try:
            datetime.strptime(self.date_entry.text(), "%Y-%m-%d")
        except ValueError:
            QMessageBox.critical(self, "错误", "日期格式不正确，请使用YYYY-MM-DD格式")
            return False
        
        try:
            datetime.strptime(self.time_entry.text(), "%H:%M")
        except ValueError:
            QMessageBox.critical(self, "错误", "时间格式不正确，请使用HH:MM格式")
            return False
        
        if self.event_type.currentText() == "Appointment":
            if not self.location_entry.text().strip():
                QMessageBox.critical(self, "错误", "约会地点不能为空")
                return False
        
        return True
    
    def save_event(self):
        """保存事件"""
        if not self.validate_input():
            return
        
        event_type = self.event_type.currentText()
        title = self.title_entry.text().strip()
        date = self.date_entry.text().strip()
        time = self.time_entry.text().strip()
        
        try:
            if event_type == "Event":
                new_event = Event(title, date, time)
            elif event_type == "Reminder":
                minutes = self.reminder_entry.value()
                new_event = Reminder(title, date, time, minutes)
            else:  # Appointment
                location = self.location_entry.text().strip()
                participants = [self.participants_listbox.item(i).text() 
                              for i in range(self.participants_listbox.count())]
                new_event = Appointment(title, date, time, location, participants)
            
            tags_str = self.tags_entry.text().strip()
            if tags_str:
                tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
                new_event.set_tags(tags)
            
            category = self.category_entry.text().strip()
            if category:
                new_event.set_category(category)
            
            if self.event:
                object.__setattr__(new_event, "_Event__id", self.event.get_id())
                object.__setattr__(new_event, "_Event__created_at", self.event.get_created_at())
            
            self.result = new_event
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "错误", f"创建事件失败: {str(e)}")


class CalendarGUI(QMainWindow):
    """日历GUI主窗口"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("个人日程提醒助手")
        self.resize(1200, 700)
        
        # 应用样式
        self.setStyleSheet(StyleManager.get_stylesheet())
        
        # 初始化服务
        self.calendar_service = CalendarService()
        self.storage_service = DatabaseService()
        
        # 加载数据
        self.load_data()
        
        # 创建界面
        self.create_widgets()
        
        # 刷新显示
        self.refresh_event_list()
        
        # 检查提醒
        self.check_reminders()
        
        # 设置自动保存定时器
        self.setup_auto_save()
    
    def create_widgets(self):
        """创建界面控件"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # 顶部工具栏
        toolbar = QWidget()
        toolbar_layout = QHBoxLayout()
        toolbar.setLayout(toolbar_layout)
        
        self.add_btn = QPushButton("➕ 添加事件")
        self.add_btn.clicked.connect(self.add_event)
        toolbar_layout.addWidget(self.add_btn)
        
        self.edit_btn = QPushButton("✏️ 编辑")
        self.edit_btn.clicked.connect(self.edit_event)
        toolbar_layout.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("🗑️ 删除")
        self.delete_btn.clicked.connect(self.delete_event)
        toolbar_layout.addWidget(self.delete_btn)
        
        toolbar_layout.addWidget(QFrame())  # 分隔符
        
        self.search_btn = QPushButton("🔍 搜索")
        self.search_btn.clicked.connect(self.search_events)
        toolbar_layout.addWidget(self.search_btn)
        
        self.stats_btn = QPushButton("📊 统计")
        self.stats_btn.clicked.connect(self.show_statistics)
        toolbar_layout.addWidget(self.stats_btn)
        
        self.backup_btn = QPushButton("💾 备份")
        self.backup_btn.clicked.connect(self.backup_data)
        toolbar_layout.addWidget(self.backup_btn)
        
        self.refresh_btn = QPushButton("🔄 刷新")
        self.refresh_btn.clicked.connect(self.refresh_event_list)
        toolbar_layout.addWidget(self.refresh_btn)
        
        # 搜索框
        search_label = QLabel("搜索:")
        self.search_entry = QLineEdit()
        self.search_entry.textChanged.connect(self.on_search)
        clear_btn = QPushButton("清除")
        clear_btn.clicked.connect(self.clear_search)
        toolbar_layout.addWidget(search_label)
        toolbar_layout.addWidget(self.search_entry)
        toolbar_layout.addWidget(clear_btn)
        
        toolbar_layout.addStretch()
        main_layout.addWidget(toolbar)
        
        # 过滤选项
        filter_widget = QWidget()
        filter_layout = QHBoxLayout()
        filter_widget.setLayout(filter_layout)
        
        filter_label = QLabel("筛选:")
        filter_label.setStyleSheet("font-weight: bold;")
        filter_layout.addWidget(filter_label)
        
        self.filter_group = QButtonGroup()
        self.filter_var = "全部"
        filter_options = ["全部", "今天", "未来7天", "过去7天", "提醒", "约会", "按标签", "按分类"]
        for option in filter_options:
            radio = QRadioButton(option)
            radio.setChecked(option == "全部")
            radio.toggled.connect(lambda checked, opt=option: self.on_filter_changed(opt) if checked else None)
            self.filter_group.addButton(radio)
            filter_layout.addWidget(radio)
        
        self.tag_filter_entry = QLineEdit()
        self.tag_filter_entry.textChanged.connect(self.apply_filter)
        self.tag_filter_entry.hide()
        
        self.category_filter_entry = QLineEdit()
        self.category_filter_entry.textChanged.connect(self.apply_filter)
        self.category_filter_entry.hide()
        
        filter_layout.addWidget(self.tag_filter_entry)
        filter_layout.addWidget(self.category_filter_entry)
        main_layout.addWidget(filter_widget)
        
        # 主内容区域
        content_layout = QHBoxLayout()
        
        # 左侧：事件列表
        list_group = QGroupBox("📅 事件列表")
        list_layout = QVBoxLayout()
        
        columns = ["日期", "时间", "标题", "类型", "分类", "标签", "详情"]
        self.table = QTableWidget()
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.doubleClicked.connect(self.view_event_details)
        
        # 设置列宽
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.Stretch)
        
        list_layout.addWidget(self.table)
        list_group.setLayout(list_layout)
        content_layout.addWidget(list_group, 2)
        
        # 右侧：统计信息
        stats_group = QGroupBox("📊 统计信息")
        stats_layout = QVBoxLayout()
        self.stats_text = QTextEdit()
        self.stats_text.setReadOnly(True)
        stats_layout.addWidget(self.stats_text)
        stats_group.setLayout(stats_layout)
        stats_group.setMaximumWidth(300)
        content_layout.addWidget(stats_group, 1)
        
        main_layout.addLayout(content_layout)
        
        # 状态栏
        self.statusBar().showMessage("就绪")
    
    def on_filter_changed(self, option):
        """筛选选项改变"""
        self.filter_var = option
        if option == "按标签":
            self.tag_filter_entry.show()
            self.category_filter_entry.hide()
        elif option == "按分类":
            self.category_filter_entry.show()
            self.tag_filter_entry.hide()
        else:
            self.tag_filter_entry.hide()
            self.category_filter_entry.hide()
        self.apply_filter()
    
    def load_data(self):
        """加载数据"""
        try:
            events_data = self.storage_service.load_events()
            if events_data:
                self.calendar_service.load_events(events_data)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载数据失败: {str(e)}")
    
    def save_data(self):
        """保存数据"""
        try:
            self.storage_service.save_events(self.calendar_service.get_all_events())
            self.statusBar().showMessage("数据已保存", 3000)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存数据失败: {str(e)}")
    
    def setup_auto_save(self):
        """设置自动保存"""
        self.save_data()
        self.auto_save_timer = QTimer()
        self.auto_save_timer.timeout.connect(self.save_data)
        self.auto_save_timer.start(60000)  # 每分钟
    
    def closeEvent(self, event):
        """窗口关闭事件"""
        self.save_data()
        event.accept()
    
    def refresh_event_list(self):
        """刷新事件列表"""
        self.table.setRowCount(0)
        
        events = self.calendar_service.get_all_events()
        
        # 应用筛选
        filter_value = self.filter_var
        if filter_value == "今天":
            today = datetime.now().strftime("%Y-%m-%d")
            events = [e for e in events if e.get_date() == today]
        elif filter_value == "未来7天":
            events = self.calendar_service.get_upcoming_events(7)
        elif filter_value == "过去7天":
            events = self.calendar_service.get_past_events(7)
        elif filter_value == "提醒":
            events = [e for e in events if isinstance(e, Reminder)]
        elif filter_value == "约会":
            events = [e for e in events if isinstance(e, Appointment)]
        elif filter_value == "按标签":
            tag = self.tag_filter_entry.text().strip()
            if tag:
                events = self.calendar_service.get_events_by_tag(tag)
        elif filter_value == "按分类":
            category = self.category_filter_entry.text().strip()
            if category:
                events = self.calendar_service.get_events_by_category(category)
        
        # 应用搜索
        search_term = self.search_entry.text().strip()
        if search_term:
            events = self.calendar_service.search_events(search_term)
            if filter_value not in ["全部", "按标签", "按分类"]:
                filtered_ids = {e.get_id() for e in events}
                events = [e for e in events if e.get_id() in filtered_ids]
        
        # 插入事件
        for idx, event in enumerate(events):
            event_type = "普通事件"
            details = ""
            
            if isinstance(event, Reminder):
                event_type = "提醒"
                details = f"提前{event.get_reminder_minutes()}分钟提醒"
            elif isinstance(event, Appointment):
                event_type = "约会"
                location = event.get_location()
                participants = ", ".join(event.get_participants())
                details = f"地点: {location}"
                if participants:
                    details += f" | 参与者: {participants}"
            
            category = event.get_category() or ""
            tags = ", ".join(event.get_tags()) if event.get_tags() else ""
            
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            # 交替行颜色
            if idx % 2 == 1:
                for col in range(self.table.columnCount()):
                    item = self.table.item(row, col)
                    if item:
                        item.setBackground(QColor(StyleManager.COLORS['alt_row']))
            
            self.table.setItem(row, 0, QTableWidgetItem(event.get_date()))
            self.table.setItem(row, 1, QTableWidgetItem(event.get_time()))
            self.table.setItem(row, 2, QTableWidgetItem(event.get_title()))
            self.table.setItem(row, 3, QTableWidgetItem(event_type))
            self.table.setItem(row, 4, QTableWidgetItem(category))
            self.table.setItem(row, 5, QTableWidgetItem(tags))
            self.table.setItem(row, 6, QTableWidgetItem(details))
            
            # 存储事件ID
            self.table.item(row, 0).setData(Qt.UserRole, event.get_id())
        
        self.statusBar().showMessage(f"显示 {len(events)} 个事件", 3000)
        self.update_statistics()
    
    def apply_filter(self):
        """应用筛选"""
        self.refresh_event_list()
    
    def on_search(self):
        """搜索事件"""
        self.refresh_event_list()
    
    def clear_search(self):
        """清除搜索"""
        self.search_entry.clear()
        self.refresh_event_list()
    
    def get_selected_event(self):
        """获取选中的事件"""
        current_row = self.table.currentRow()
        if current_row < 0:
            return None
        
        event_id = self.table.item(current_row, 0).data(Qt.UserRole)
        if event_id:
            return self.calendar_service.get_event_by_id(event_id)
        return None
    
    def add_event(self):
        """添加事件"""
        dialog = EventDialog(self, calendar_service=self.calendar_service)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            if self.calendar_service.add_event(dialog.result):
                QMessageBox.information(self, "成功", "事件已添加")
                self.refresh_event_list()
                self.save_data()
            else:
                QMessageBox.critical(self, "错误", "添加事件失败")
    
    def edit_event(self):
        """编辑事件"""
        event = self.get_selected_event()
        if not event:
            QMessageBox.warning(self, "警告", "请先选择要编辑的事件")
            return
        
        dialog = EventDialog(self, event=event, calendar_service=self.calendar_service)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            self.calendar_service.remove_event(event.get_id())
            self.calendar_service.add_event(dialog.result)
            QMessageBox.information(self, "成功", "事件已更新")
            self.refresh_event_list()
            self.save_data()
    
    def delete_event(self):
        """删除事件"""
        event = self.get_selected_event()
        if not event:
            QMessageBox.warning(self, "警告", "请先选择要删除的事件")
            return
        
        reply = QMessageBox.question(self, "确认", f"确定要删除事件 '{event.get_title()}' 吗？",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            if self.calendar_service.remove_event(event.get_id()):
                QMessageBox.information(self, "成功", "事件已删除")
                self.refresh_event_list()
                self.save_data()
            else:
                QMessageBox.critical(self, "错误", "删除事件失败")
    
    def view_event_details(self):
        """查看事件详情"""
        event = self.get_selected_event()
        if not event:
            return
        
        dialog = QDialog(self)
        dialog.setWindowTitle("事件详情")
        dialog.resize(450, 350)
        layout = QVBoxLayout()
        
        text = QTextEdit()
        text.setReadOnly(True)
        text.setText(event.display_details())
        layout.addWidget(text)
        
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)
        
        dialog.setLayout(layout)
        dialog.exec_()
    
    def search_events(self):
        """搜索事件对话框"""
        keyword, ok = QInputDialog.getText(self, "搜索", "请输入搜索关键词:")
        if ok and keyword:
            self.search_entry.setText(keyword)
            self.refresh_event_list()
    
    def show_statistics(self):
        """显示统计信息"""
        stats = self.calendar_service.get_statistics()
        
        dialog = QDialog(self)
        dialog.setWindowTitle("事件统计")
        dialog.resize(380, 320)
        layout = QVBoxLayout()
        
        text = QTextEdit()
        text.setReadOnly(True)
        stats_text = f"""
事件统计信息
{'=' * 30}

总事件数: {stats['total']}
  普通事件: {stats['events']}
  提醒: {stats['reminders']}
  约会: {stats['appointments']}

今日事件: {stats['today']} 个
未来7天: {stats['upcoming_7days']} 个事件
        """
        text.setText(stats_text)
        layout.addWidget(text)
        
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)
        
        dialog.setLayout(layout)
        dialog.exec_()
    
    def update_statistics(self):
        """更新统计信息"""
        stats = self.calendar_service.get_statistics()
        
        stats_text = f"""统计信息
{'=' * 25}

总事件数: {stats['total']}
  普通事件: {stats['events']}
  提醒: {stats['reminders']}
  约会: {stats['appointments']}

今日事件: {stats['today']}
未来7天: {stats['upcoming_7days']}

更新时间:
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        """
        
        self.stats_text.setText(stats_text)
    
    def backup_data(self):
        """备份数据"""
        if self.storage_service.backup_events():
            QMessageBox.information(self, "成功", "数据已备份")
        else:
            QMessageBox.critical(self, "错误", "备份失败")
    
    def check_reminders(self):
        """检查提醒"""
        reminders = self.calendar_service.check_reminders()
        if reminders:
            reminder_text = "\n".join([f"• {r.get_title()} ({r.get_date()} {r.get_time()})" 
                                     for r in reminders])
            QMessageBox.warning(self, "提醒", f"以下事件需要提醒：\n\n{reminder_text}")
        
        # 每5分钟检查一次
        QTimer.singleShot(300000, self.check_reminders)


def main():
    """主函数"""
    app = QApplication(sys.argv)
    window = CalendarGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
