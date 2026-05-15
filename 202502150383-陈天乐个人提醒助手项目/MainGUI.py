# Personal_Itinerary_assistant/MainGUI.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta
from CalendarService import CalendarService
from DatabaseService import DatabaseService
from Event import Event
from Reminder import Reminder
from Appointment import Appointment
import threading


class StyleManager:
    """样式管理器，集中管理所有GUI样式配置"""
    
    # 颜色主题定义
    COLORS = {
        'primary': '#3498db',        # 主色调 - 蓝色
        'primary_dark': '#2980b9',   # 深蓝色
        'secondary': '#2c3e50',      # 次色调 - 深灰蓝
        'background': '#f5f5f5',     # 背景色 - 浅灰
        'surface': '#ffffff',        # 表面色 - 白色
        'text': '#2c3e50',           # 文本色 - 深灰
        'text_light': '#7f8c8d',     # 浅文本色
        'accent': '#27ae60',         # 强调色 - 绿色
        'border': '#e0e0e0',         # 边框色 - 浅灰
        'hover': '#ecf0f1',          # 悬停色
        'selected': '#3498db',       # 选中色
        'alt_row': '#f9f9f9',        # 交替行颜色
    }
    
    # 字体配置
    # tkinter的font参数格式：(font_family, size) 或 (font_family, size, style)
    FONTS = {
        'default': ('Microsoft YaHei UI', 9),
        'heading': ('Microsoft YaHei UI', 10, 'bold'),
        'small': ('Microsoft YaHei UI', 8),
    }
    
    @staticmethod
    def setup_styles(root):
        """
        配置所有组件的样式
        
        Args:
            root: tkinter根窗口对象
        """
        style = ttk.Style()
        
        # 使用clam主题作为基础（跨平台兼容性好）
        available_themes = style.theme_names()
        if 'clam' in available_themes:
            style.theme_use('clam')
        elif 'vista' in available_themes:
            style.theme_use('vista')
        elif 'xpnative' in available_themes:
            style.theme_use('xpnative')
        
        colors = StyleManager.COLORS
        fonts = StyleManager.FONTS
        
        # 配置按钮样式
        style.configure('TButton',
                       background=colors['primary'],
                       foreground='white',
                       borderwidth=1,
                       relief='flat',
                       padding=(10, 5),
                       font=fonts['default'])
        style.map('TButton',
                 background=[('active', colors['primary_dark']),
                            ('pressed', colors['primary_dark'])],
                 relief=[('pressed', 'sunken')])
        
        # 配置工具栏按钮样式（稍小一些）
        style.configure('Toolbar.TButton',
                       background=colors['surface'],
                       foreground=colors['text'],
                       borderwidth=1,
                       relief='flat',
                       padding=(8, 4),
                       font=fonts['default'])
        style.map('Toolbar.TButton',
                 background=[('active', colors['hover']),
                            ('pressed', colors['border'])])
        
        # 配置输入框样式
        style.configure('TEntry',
                       fieldbackground=colors['surface'],
                       foreground=colors['text'],
                       borderwidth=1,
                       relief='solid',
                       padding=5,
                       font=fonts['default'])
        style.map('TEntry',
                 fieldbackground=[('focus', colors['surface'])],
                 bordercolor=[('focus', colors['primary'])])
        
        # 配置标签样式
        style.configure('TLabel',
                       background=colors['background'],
                       foreground=colors['text'],
                       font=fonts['default'],
                       padding=2)
        
        # 配置标题标签样式
        style.configure('Heading.TLabel',
                       background=colors['background'],
                       foreground=colors['text'],
                       font=fonts['heading'],
                       padding=2)
        
        # 配置状态栏样式
        style.configure('Status.TLabel',
                       background=colors['border'],
                       foreground=colors['text'],
                       relief='sunken',
                       font=fonts['small'],
                       padding=(5, 3))
        
        # 配置框架样式
        style.configure('TFrame',
                       background=colors['background'])
        
        # 配置LabelFrame样式
        style.configure('TLabelFrame',
                       background=colors['background'],
                       foreground=colors['text'],
                       borderwidth=1,
                       relief='solid')
        style.configure('TLabelFrame.Label',
                       background=colors['background'],
                       foreground=colors['text'],
                       font=fonts['heading'])
        
        # 配置Treeview样式（事件列表）
        style.configure('Treeview',
                       background=colors['surface'],
                       foreground=colors['text'],
                       fieldbackground=colors['surface'],
                       borderwidth=1,
                       font=fonts['default'])
        style.configure('Treeview.Heading',
                       background=colors['secondary'],
                       foreground='white',
                       relief='flat',
                       font=fonts['heading'],
                       padding=5)
        style.map('Treeview',
                 background=[('selected', colors['selected'])],
                 foreground=[('selected', 'white')])
        
        # 配置Treeview交替行颜色
        style.configure('Treeview',
                       rowheight=25)
        
        # 配置单选按钮样式
        style.configure('TRadiobutton',
                       background=colors['background'],
                       foreground=colors['text'],
                       font=fonts['default'],
                       padding=3)
        
        # 配置复选框样式
        style.configure('TCheckbutton',
                       background=colors['background'],
                       foreground=colors['text'],
                       font=fonts['default'],
                       padding=3)
        
        # 配置组合框样式
        style.configure('TCombobox',
                       fieldbackground=colors['surface'],
                       foreground=colors['text'],
                       borderwidth=1,
                       padding=5,
                       font=fonts['default'])
        
        # 配置Spinbox样式
        style.configure('TSpinbox',
                       fieldbackground=colors['surface'],
                       foreground=colors['text'],
                       borderwidth=1,
                       padding=5,
                       font=fonts['default'])
        
        # 配置滚动条样式
        style.configure('TScrollbar',
                       background=colors['border'],
                       troughcolor=colors['background'],
                       borderwidth=0,
                       arrowcolor=colors['text'],
                       width=12)
        style.map('TScrollbar',
                 background=[('active', colors['text_light'])],
                 arrowcolor=[('active', colors['primary'])])
        
        # 配置分隔线样式
        style.configure('TSeparator',
                       background=colors['border'])
        
        # 设置主窗口背景色
        root.configure(bg=colors['background'])


class EventDialog:
    """添加/编辑事件的对话框"""
    
    def __init__(self, parent, event=None, calendar_service=None):
        self.parent = parent
        self.event = event
        self.calendar_service = calendar_service
        self.result = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("添加事件" if event is None else "编辑事件")
        self.dialog.geometry("520x680")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # 设置对话框背景色
        self.dialog.configure(bg=StyleManager.COLORS['background'])
        
        # 居中显示
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
        
        self.create_widgets()
        if event:
            self.load_event_data()
    
    def create_widgets(self):
        """创建对话框控件"""
        # 事件类型
        ttk.Label(self.dialog, text="事件类型:", style='Heading.TLabel').grid(row=0, column=0, sticky="w", padx=15, pady=8)
        self.event_type = ttk.Combobox(self.dialog, values=["Event", "Reminder", "Appointment"], 
                                       state="readonly", width=22)
        self.event_type.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        self.event_type.current(0)
        self.event_type.bind("<<ComboboxSelected>>", self.on_type_change)
        
        # 标题
        ttk.Label(self.dialog, text="标题:*", style='Heading.TLabel').grid(row=1, column=0, sticky="w", padx=15, pady=8)
        self.title_entry = ttk.Entry(self.dialog, width=32)
        self.title_entry.grid(row=1, column=1, padx=10, pady=8, sticky="ew", columnspan=2)
        
        # 日期
        ttk.Label(self.dialog, text="日期 (YYYY-MM-DD):*", style='Heading.TLabel').grid(row=2, column=0, sticky="w", padx=15, pady=8)
        date_frame = ttk.Frame(self.dialog)
        date_frame.grid(row=2, column=1, padx=10, pady=8, sticky="ew")
        self.date_entry = ttk.Entry(date_frame, width=25)
        self.date_entry.pack(side="left", fill="x", expand=True)
        today_btn = ttk.Button(date_frame, text="今天", command=self.set_today, width=8, style='Toolbar.TButton')
        today_btn.pack(side="left", padx=(8, 0))
        self.dialog.columnconfigure(1, weight=1)
        
        # 时间
        ttk.Label(self.dialog, text="时间 (HH:MM):*", style='Heading.TLabel').grid(row=3, column=0, sticky="w", padx=15, pady=8)
        self.time_entry = ttk.Entry(self.dialog, width=32)
        self.time_entry.grid(row=3, column=1, padx=10, pady=8, sticky="ew", columnspan=2)
        
        # 提醒时间（仅Reminder）
        self.reminder_frame = ttk.Frame(self.dialog)
        ttk.Label(self.reminder_frame, text="提前提醒（分钟）:", style='Heading.TLabel').grid(row=0, column=0, sticky="w", padx=15, pady=8)
        self.reminder_entry = ttk.Spinbox(self.reminder_frame, from_=0, to=1440, width=28)
        self.reminder_entry.set(15)
        self.reminder_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        self.reminder_frame.grid(row=4, column=0, columnspan=3, sticky="ew", padx=15)
        self.reminder_frame.grid_remove()
        
        # 地点和参与者（仅Appointment）
        self.appointment_frame = ttk.Frame(self.dialog)
        ttk.Label(self.appointment_frame, text="地点:*", style='Heading.TLabel').grid(row=0, column=0, sticky="w", padx=15, pady=8)
        self.location_entry = ttk.Entry(self.appointment_frame, width=32)
        self.location_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew", columnspan=2)
        
        ttk.Label(self.appointment_frame, text="参与者:", style='Heading.TLabel').grid(row=1, column=0, sticky="nw", padx=15, pady=8)
        participants_frame = ttk.Frame(self.appointment_frame)
        participants_frame.grid(row=1, column=1, padx=10, pady=8, sticky="ew")
        
        # 美化Listbox
        self.participants_listbox = tk.Listbox(participants_frame, 
                                               height=5, 
                                               width=28,
                                               bg=StyleManager.COLORS['surface'],
                                               fg=StyleManager.COLORS['text'],
                                               font=StyleManager.FONTS['default'],
                                               relief='solid',
                                               borderwidth=1,
                                               highlightthickness=1,
                                               highlightbackground=StyleManager.COLORS['border'],
                                               highlightcolor=StyleManager.COLORS['primary'])
        self.participants_listbox.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(participants_frame, orient="vertical", command=self.participants_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.participants_listbox.config(yscrollcommand=scrollbar.set)
        
        participants_btn_frame = ttk.Frame(self.appointment_frame)
        participants_btn_frame.grid(row=1, column=2, padx=8, pady=8)
        
        self.add_participant_entry = ttk.Entry(participants_btn_frame, width=16)
        self.add_participant_entry.pack(pady=3)
        add_btn = ttk.Button(participants_btn_frame, text="添加", command=self.add_participant, width=16, style='Toolbar.TButton')
        add_btn.pack(pady=3)
        remove_btn = ttk.Button(participants_btn_frame, text="删除选中", command=self.remove_participant, width=16, style='Toolbar.TButton')
        remove_btn.pack(pady=3)
        
        self.appointment_frame.grid(row=5, column=0, columnspan=3, sticky="ew", padx=15)
        self.appointment_frame.grid_remove()
        
        # 标签
        ttk.Label(self.dialog, text="标签:", style='Heading.TLabel').grid(row=6, column=0, sticky="w", padx=15, pady=8)
        self.tags_entry = ttk.Entry(self.dialog, width=32)
        self.tags_entry.grid(row=6, column=1, padx=10, pady=8, sticky="ew")
        ttk.Label(self.dialog, text="(用逗号分隔)", font=StyleManager.FONTS['small']).grid(row=6, column=2, sticky="w", padx=5)
        
        # 分类
        ttk.Label(self.dialog, text="分类:", style='Heading.TLabel').grid(row=7, column=0, sticky="w", padx=15, pady=8)
        self.category_entry = ttk.Entry(self.dialog, width=32)
        self.category_entry.grid(row=7, column=1, padx=10, pady=8, sticky="ew", columnspan=2)
        
        # 按钮
        button_frame = ttk.Frame(self.dialog)
        button_frame.grid(row=8, column=0, columnspan=3, pady=25)
        
        ttk.Button(button_frame, text="✓ 确定", command=self.save_event, width=18).pack(side="left", padx=8)
        ttk.Button(button_frame, text="✗ 取消", command=self.cancel, width=18, style='Toolbar.TButton').pack(side="left", padx=8)
        
        # 配置网格权重
        self.dialog.columnconfigure(1, weight=1)
    
    def on_type_change(self, event=None):
        """当事件类型改变时"""
        event_type = self.event_type.get()
        if event_type == "Reminder":
            self.reminder_frame.grid()
            self.appointment_frame.grid_remove()
        elif event_type == "Appointment":
            self.appointment_frame.grid()
            self.reminder_frame.grid_remove()
        else:
            self.reminder_frame.grid_remove()
            self.appointment_frame.grid_remove()
    
    def set_today(self):
        """设置日期为今天"""
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    
    def add_participant(self):
        """添加参与者"""
        participant = self.add_participant_entry.get().strip()
        if participant:
            self.participants_listbox.insert(tk.END, participant)
            self.add_participant_entry.delete(0, tk.END)
    
    def remove_participant(self):
        """删除选中的参与者"""
        selection = self.participants_listbox.curselection()
        if selection:
            self.participants_listbox.delete(selection[0])
    
    def load_event_data(self):
        """加载现有事件数据"""
        if isinstance(self.event, Reminder):
            self.event_type.current(1)
            self.reminder_entry.set(self.event.get_reminder_minutes())
        elif isinstance(self.event, Appointment):
            self.event_type.current(2)
            self.location_entry.insert(0, self.event.get_location())
            for p in self.event.get_participants():
                self.participants_listbox.insert(tk.END, p)
        else:
            self.event_type.current(0)
        
        self.title_entry.insert(0, self.event.get_title())
        self.date_entry.insert(0, self.event.get_date())
        self.time_entry.insert(0, self.event.get_time())
        
        # 加载标签和分类
        tags = self.event.get_tags()
        if tags:
            self.tags_entry.insert(0, ", ".join(tags))
        category = self.event.get_category()
        if category:
            self.category_entry.insert(0, category)
        
        self.on_type_change()
    
    def validate_input(self):
        """验证输入"""
        if not self.title_entry.get().strip():
            messagebox.showerror("错误", "标题不能为空")
            return False
        
        # 验证日期
        try:
            datetime.strptime(self.date_entry.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("错误", "日期格式不正确，请使用YYYY-MM-DD格式")
            return False
        
        # 验证时间
        try:
            datetime.strptime(self.time_entry.get(), "%H:%M")
        except ValueError:
            messagebox.showerror("错误", "时间格式不正确，请使用HH:MM格式")
            return False
        
        if self.event_type.get() == "Appointment":
            if not self.location_entry.get().strip():
                messagebox.showerror("错误", "约会地点不能为空")
                return False
        
        return True
    
    def save_event(self):
        """保存事件"""
        if not self.validate_input():
            return
        
        event_type = self.event_type.get()
        title = self.title_entry.get().strip()
        date = self.date_entry.get().strip()
        time = self.time_entry.get().strip()
        
        try:
            if event_type == "Event":
                new_event = Event(title, date, time)
            elif event_type == "Reminder":
                minutes = int(self.reminder_entry.get())
                new_event = Reminder(title, date, time, minutes)
            else:  # Appointment
                location = self.location_entry.get().strip()
                participants = list(self.participants_listbox.get(0, tk.END))
                new_event = Appointment(title, date, time, location, participants)
            
            # 设置标签和分类
            tags_str = self.tags_entry.get().strip()
            if tags_str:
                tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
                new_event.set_tags(tags)
            
            category = self.category_entry.get().strip()
            if category:
                new_event.set_category(category)
            
            # 如果是编辑模式，需要保留原始ID
            if self.event:
                object.__setattr__(new_event, "_Event__id", self.event.get_id())
                object.__setattr__(new_event, "_Event__created_at", self.event.get_created_at())
            
            self.result = new_event
            self.dialog.destroy()
        except Exception as e:
            messagebox.showerror("错误", f"创建事件失败: {str(e)}")
    
    def cancel(self):
        """取消"""
        self.dialog.destroy()


class CalendarGUI:
    """日历GUI主窗口"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("个人日程提醒助手")
        self.root.geometry("1200x700")
        
        # 应用样式
        StyleManager.setup_styles(self.root)
        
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
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_widgets(self):
        """创建界面控件"""
        # 顶部工具栏
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill="x", padx=10, pady=8)
        
        # 使用Unicode符号美化按钮文本
        ttk.Button(toolbar, text="➕ 添加事件", command=self.add_event, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Button(toolbar, text="✏️ 编辑", command=self.edit_event, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Button(toolbar, text="🗑️ 删除", command=self.delete_event, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Separator(toolbar, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(toolbar, text="🔍 搜索", command=self.search_events, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Button(toolbar, text="📊 统计", command=self.show_statistics, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Button(toolbar, text="💾 备份", command=self.backup_data, style='Toolbar.TButton').pack(side="left", padx=3)
        ttk.Button(toolbar, text="🔄 刷新", command=self.refresh_event_list, style='Toolbar.TButton').pack(side="left", padx=3)
        
        # 搜索框
        search_frame = ttk.Frame(toolbar)
        search_frame.pack(side="right", padx=5)
        ttk.Label(search_frame, text="搜索:").pack(side="left", padx=3)
        self.search_entry = ttk.Entry(search_frame, width=20)
        self.search_entry.pack(side="left", padx=3)
        self.search_entry.bind("<KeyRelease>", self.on_search)
        ttk.Button(search_frame, text="清除", command=self.clear_search, style='Toolbar.TButton').pack(side="left", padx=3)
        
        # 过滤选项
        filter_frame = ttk.Frame(self.root)
        filter_frame.pack(fill="x", padx=10, pady=8)
        
        ttk.Label(filter_frame, text="筛选:", style='Heading.TLabel').pack(side="left", padx=5)
        self.filter_var = tk.StringVar(value="全部")
        filter_options = ["全部", "今天", "未来7天", "过去7天", "提醒", "约会", "按标签", "按分类"]
        for option in filter_options:
            ttk.Radiobutton(filter_frame, text=option, variable=self.filter_var, 
                          value=option, command=self.apply_filter).pack(side="left", padx=6)
        
        # 标签和分类筛选输入（初始隐藏）
        self.tag_filter_var = tk.StringVar()
        self.category_filter_var = tk.StringVar()
        self.tag_filter_entry = ttk.Entry(filter_frame, textvariable=self.tag_filter_var, width=15)
        self.tag_filter_entry.bind("<KeyRelease>", lambda e: self.apply_filter())
        self.category_filter_entry = ttk.Entry(filter_frame, textvariable=self.category_filter_var, width=15)
        self.category_filter_entry.bind("<KeyRelease>", lambda e: self.apply_filter())
        # 初始状态：隐藏筛选输入框
        self.tag_filter_entry.pack_forget()
        self.category_filter_entry.pack_forget()
        
        # 主内容区域
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=8)
        
        # 左侧：事件列表
        list_frame = ttk.LabelFrame(main_frame, text="📅 事件列表")
        list_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        # 创建Treeview
        columns = ("日期", "时间", "标题", "类型", "分类", "标签", "详情")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=20)
        
        # 设置列宽和对齐
        self.tree.heading("日期", text="日期")
        self.tree.heading("时间", text="时间")
        self.tree.heading("标题", text="标题")
        self.tree.heading("类型", text="类型")
        self.tree.heading("分类", text="分类")
        self.tree.heading("标签", text="标签")
        self.tree.heading("详情", text="详情")
        
        self.tree.column("日期", width=100, anchor="center")
        self.tree.column("时间", width=80, anchor="center")
        self.tree.column("标题", width=150)
        self.tree.column("类型", width=80, anchor="center")
        self.tree.column("分类", width=80, anchor="center")
        self.tree.column("标签", width=120)
        self.tree.column("详情", width=200)
        
        # 滚动条
        scrollbar_y = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(list_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")
        
        # 双击查看详情
        self.tree.bind("<Double-1>", lambda e: self.view_event_details())
        
        # 为交替行设置标签样式（使用tag_configure）
        self.tree.tag_configure('even', background=StyleManager.COLORS['surface'])
        self.tree.tag_configure('odd', background=StyleManager.COLORS['alt_row'])
        
        # 右侧：统计信息
        stats_frame = ttk.LabelFrame(main_frame, text="📊 统计信息", width=250)
        stats_frame.pack(side="right", fill="y", padx=5)
        stats_frame.pack_propagate(False)
        
        # 配置统计文本区域的样式
        self.stats_text = tk.Text(stats_frame, width=30, height=20, wrap="word",
                                  bg=StyleManager.COLORS['surface'],
                                  fg=StyleManager.COLORS['text'],
                                  font=StyleManager.FONTS['default'],
                                  relief='flat',
                                  borderwidth=1,
                                  highlightthickness=1,
                                  highlightbackground=StyleManager.COLORS['border'],
                                  highlightcolor=StyleManager.COLORS['primary'],
                                  padx=10, pady=10)
        self.stats_text.pack(fill="both", expand=True, padx=8, pady=8)
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, style='Status.TLabel')
        status_bar.pack(side="bottom", fill="x")
        
        # 更新统计信息
        self.update_statistics()
    
    def load_data(self):
        """加载数据"""
        try:
            events_data = self.storage_service.load_events()
            if events_data:
                self.calendar_service.load_events(events_data)
        except Exception as e:
            messagebox.showerror("错误", f"加载数据失败: {str(e)}")
    
    def save_data(self):
        """保存数据"""
        try:
            self.storage_service.save_events(self.calendar_service.get_all_events())
            self.status_var.set("数据已保存")
        except Exception as e:
            messagebox.showerror("错误", f"保存数据失败: {str(e)}")
    
    def setup_auto_save(self):
        """设置自动保存"""
        self.save_data()
        self.root.after(60000, self.setup_auto_save)  # 每分钟自动保存一次
    
    def on_closing(self):
        """窗口关闭事件"""
        self.save_data()
        self.root.destroy()
    
    def refresh_event_list(self):
        """刷新事件列表"""
        # 清除现有项
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 获取所有事件
        events = self.calendar_service.get_all_events()
        
        # 应用筛选
        filter_value = self.filter_var.get()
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
            tag = self.tag_filter_var.get().strip()
            if tag:
                events = self.calendar_service.get_events_by_tag(tag)
            # 显示标签输入框
            self.tag_filter_entry.pack(side="left", padx=5)
            self.category_filter_entry.pack_forget()
        elif filter_value == "按分类":
            category = self.category_filter_var.get().strip()
            if category:
                events = self.calendar_service.get_events_by_category(category)
            # 显示分类输入框
            self.category_filter_entry.pack(side="left", padx=5)
            self.tag_filter_entry.pack_forget()
        else:
            # 隐藏筛选输入框
            self.tag_filter_entry.pack_forget()
            self.category_filter_entry.pack_forget()
        
        # 应用搜索（支持标题和标签搜索）
        search_term = self.search_entry.get().strip()
        if search_term:
            events = self.calendar_service.search_events(search_term)
            # 进一步筛选已筛选的事件
            if filter_value not in ["全部", "按标签", "按分类"]:
                filtered_ids = {e.get_id() for e in events}
                events = [e for e in events if e.get_id() in filtered_ids]
        
        # 插入事件（实现交替行颜色）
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
            
            # 获取分类和标签
            category = event.get_category() or ""
            tags = ", ".join(event.get_tags()) if event.get_tags() else ""
            
            # 交替行颜色
            row_tag = 'even' if idx % 2 == 0 else 'odd'
            item_id = self.tree.insert("", "end", values=(
                event.get_date(),
                event.get_time(),
                event.get_title(),
                event_type,
                category,
                tags,
                details
            ), tags=(event.get_id(), row_tag))
        
        self.status_var.set(f"显示 {len(events)} 个事件")
        self.update_statistics()
    
    def apply_filter(self):
        """应用筛选"""
        self.refresh_event_list()
    
    def on_search(self, event=None):
        """搜索事件"""
        self.refresh_event_list()
    
    def clear_search(self):
        """清除搜索"""
        self.search_entry.delete(0, tk.END)
        self.refresh_event_list()
    
    def get_selected_event(self):
        """获取选中的事件"""
        selection = self.tree.selection()
        if not selection:
            return None
        
        item = self.tree.item(selection[0])
        event_id = item['tags'][0] if item['tags'] else None
        if event_id:
            return self.calendar_service.get_event_by_id(event_id)
        return None
    
    def add_event(self):
        """添加事件"""
        dialog = EventDialog(self.root, calendar_service=self.calendar_service)
        self.root.wait_window(dialog.dialog)
        
        if dialog.result:
            if self.calendar_service.add_event(dialog.result):
                messagebox.showinfo("成功", "事件已添加")
                self.refresh_event_list()
                self.save_data()
            else:
                messagebox.showerror("错误", "添加事件失败")
    
    def edit_event(self):
        """编辑事件"""
        event = self.get_selected_event()
        if not event:
            messagebox.showwarning("警告", "请先选择要编辑的事件")
            return
        
        dialog = EventDialog(self.root, event=event, calendar_service=self.calendar_service)
        self.root.wait_window(dialog.dialog)
        
        if dialog.result:
            # 删除旧事件
            self.calendar_service.remove_event(event.get_id())
            # 添加新事件
            self.calendar_service.add_event(dialog.result)
            messagebox.showinfo("成功", "事件已更新")
            self.refresh_event_list()
            self.save_data()
    
    def delete_event(self):
        """删除事件"""
        event = self.get_selected_event()
        if not event:
            messagebox.showwarning("警告", "请先选择要删除的事件")
            return
        
        if messagebox.askyesno("确认", f"确定要删除事件 '{event.get_title()}' 吗？"):
            if self.calendar_service.remove_event(event.get_id()):
                messagebox.showinfo("成功", "事件已删除")
                self.refresh_event_list()
                self.save_data()
            else:
                messagebox.showerror("错误", "删除事件失败")
    
    def view_event_details(self):
        """查看事件详情"""
        event = self.get_selected_event()
        if not event:
            return
        
        details_window = tk.Toplevel(self.root)
        details_window.title("事件详情")
        details_window.geometry("450x350")
        details_window.configure(bg=StyleManager.COLORS['background'])
        
        text = tk.Text(details_window, wrap="word", 
                      padx=15, pady=15,
                      bg=StyleManager.COLORS['surface'],
                      fg=StyleManager.COLORS['text'],
                      font=StyleManager.FONTS['default'],
                      relief='flat',
                      borderwidth=1,
                      highlightthickness=1,
                      highlightbackground=StyleManager.COLORS['border'],
                      highlightcolor=StyleManager.COLORS['primary'])
        text.pack(fill="both", expand=True, padx=10, pady=10)
        
        text.insert("1.0", event.display_details())
        text.config(state="disabled")
        
        ttk.Button(details_window, text="关闭", command=details_window.destroy, width=15).pack(pady=10)
    
    def search_events(self):
        """搜索事件对话框"""
        keyword = simpledialog.askstring("搜索", "请输入搜索关键词:")
        if keyword:
            self.search_entry.delete(0, tk.END)
            self.search_entry.insert(0, keyword)
            self.refresh_event_list()
    
    def show_statistics(self):
        """显示统计信息"""
        stats = self.calendar_service.get_statistics()
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("事件统计")
        stats_window.geometry("380x320")
        stats_window.configure(bg=StyleManager.COLORS['background'])
        
        text = tk.Text(stats_window, wrap="word", 
                      padx=25, pady=25, 
                      font=StyleManager.FONTS['default'],
                      bg=StyleManager.COLORS['surface'],
                      fg=StyleManager.COLORS['text'],
                      relief='flat',
                      borderwidth=1,
                      highlightthickness=1,
                      highlightbackground=StyleManager.COLORS['border'],
                      highlightcolor=StyleManager.COLORS['primary'])
        text.pack(fill="both", expand=True, padx=10, pady=10)
        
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
        
        text.insert("1.0", stats_text)
        text.config(state="disabled")
        
        ttk.Button(stats_window, text="关闭", command=stats_window.destroy, width=15).pack(pady=10)
    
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
        
        self.stats_text.delete("1.0", tk.END)
        self.stats_text.insert("1.0", stats_text)
        self.stats_text.config(state="disabled")
    
    def backup_data(self):
        """备份数据"""
        if self.storage_service.backup_events():
            messagebox.showinfo("成功", "数据已备份")
        else:
            messagebox.showerror("错误", "备份失败")
    
    def check_reminders(self):
        """检查提醒"""
        reminders = self.calendar_service.check_reminders()
        if reminders:
            reminder_text = "\n".join([f"• {r.get_title()} ({r.get_date()} {r.get_time()})" 
                                     for r in reminders])
            messagebox.showwarning("提醒", f"以下事件需要提醒：\n\n{reminder_text}")
        
        # 每5分钟检查一次
        self.root.after(300000, self.check_reminders)


def main():
    """主函数"""
    root = tk.Tk()
    app = CalendarGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

