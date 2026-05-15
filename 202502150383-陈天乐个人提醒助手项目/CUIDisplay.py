# Personal_Itinerary_assistant/CUIDisplay.py
# 这个文件定义了现代化的命令行界面显示类，使用rich库提供美观的终端界面
"""
现代化的CUI显示模块
使用rich库提供美观的终端界面
"""
# 导入rich库的各种组件，用于美化终端输出
from rich.console import Console  # 控制台对象，用于输出文本
from rich.table import Table  # 表格组件，用于显示表格
from rich.panel import Panel  # 面板组件，用于显示带边框的内容
from rich.text import Text  # 文本组件，用于格式化文本
from rich.prompt import Prompt, Confirm  # 提示组件，用于获取用户输入
from rich.layout import Layout  # 布局组件，用于排列内容
from rich.align import Align  # 对齐组件，用于对齐文本
from rich import box  # 边框样式
# 导入类型提示模块
from typing import List, Any, Optional
# 导入datetime模块，用于获取当前时间
from datetime import datetime
# 导入sys模块，用于系统相关操作
import sys

# 创建全局console对象，用于在整个程序中输出内容
console = Console()


class ModernCUI:
    """
    现代化CUI显示类
    这个类提供了各种美化终端输出的方法，让命令行界面更美观易用
    """
    
    # 颜色主题定义（字典格式，键是颜色名称，值是对应的颜色代码）
    COLORS = {
        'primary': 'cyan',  # 主色调 - 青色，用于主要元素
        'success': 'green',  # 成功色 - 绿色，用于成功消息
        'warning': 'yellow',  # 警告色 - 黄色，用于警告消息
        'error': 'red',  # 错误色 - 红色，用于错误消息
        'info': 'blue',  # 信息色 - 蓝色，用于信息消息
        'muted': 'dim white',  # 弱化色 - 暗淡的白色，用于次要信息
        'highlight': 'bright_white',  # 高亮色 - 亮白色，用于强调
        'accent': 'magenta'  # 强调色 - 洋红色，用于特殊强调
    }
    
    # 图标/符号定义（字典格式，键是图标名称，值是对应的Unicode字符）
    ICONS = {
        'success': '✓',  # 成功图标 - 对勾
        'error': '✗',  # 错误图标 - 叉号
        'warning': '⚠',  # 警告图标 - 警告符号
        'info': 'ℹ',  # 信息图标 - 信息符号
        'event': '📅',  # 事件图标 - 日历
        'reminder': '⏰',  # 提醒图标 - 闹钟
        'appointment': '👥',  # 约会图标 - 人群
        'tag': '🏷',  # 标签图标 - 标签
        'category': '📁',  # 分类图标 - 文件夹
        'arrow': '→',  # 箭头图标 - 右箭头
        'star': '★',  # 星星图标 - 实心星
        'check': '✓',  # 检查图标 - 对勾
        'cross': '✗'  # 叉号图标 - 叉号
    }
    
    @staticmethod
    def print_header(title: str, subtitle: str = "") -> None:
        """
        打印美化的标题
        这个方法在终端中显示一个带边框的美化标题

        Args:
            title (str): 主标题，例如"欢迎使用个人日程提醒助手"
            subtitle (str): 副标题，可选，例如"Personal Itinerary Assistant"
        """
        # 获取当前时间，格式化为"YYYY-MM-DD HH:MM"格式
        now = datetime.now().strftime('%Y-%m-%d %H:%M')
        # 构建标题文本，使用rich的标记语法设置颜色和粗体
        # [bold cyan]...[/bold cyan] 表示粗体青色
        header_text = f"[bold {ModernCUI.COLORS['primary']}]{title}[/bold {ModernCUI.COLORS['primary']}]"
        # 如果有副标题，添加到标题文本中（使用暗淡样式）
        if subtitle:
            header_text += f"\n[dim]{subtitle}[/dim]"
        # 添加当前时间信息（使用暗淡样式）
        header_text += f"\n[dim]当前时间: {now}[/dim]"
        
        # 打印一个空行（用于间距）
        console.print()
        # 创建一个面板（带边框的容器），居中显示标题文本
        console.print(Panel(
            Align.center(header_text),  # 居中对齐标题文本
            border_style=ModernCUI.COLORS['primary'],  # 边框颜色使用主色调
            box=box.ROUNDED,  # 使用圆角边框样式
            padding=(1, 2)  # 内边距：上下1行，左右2个字符
        ))
        # 打印一个空行（用于间距）
        console.print()
    
    @staticmethod
    def print_success(message: str) -> None:
        """
        打印成功消息
        这个方法在终端中显示绿色的成功消息，带有成功图标

        Args:
            message (str): 要显示的成功消息文本
        """
        # 使用rich的标记语法，显示绿色文本和成功图标
        # [green]...[/green] 表示绿色文本
        console.print(f"[{ModernCUI.COLORS['success']}]{ModernCUI.ICONS['success']} {message}[/{ModernCUI.COLORS['success']}]")
    
    @staticmethod
    def print_error(message: str) -> None:
        """
        打印错误消息
        这个方法在终端中显示红色的错误消息，带有错误图标

        Args:
            message (str): 要显示的错误消息文本
        """
        # 使用rich的标记语法，显示红色文本和错误图标
        console.print(f"[{ModernCUI.COLORS['error']}]{ModernCUI.ICONS['error']} {message}[/{ModernCUI.COLORS['error']}]")
    
    @staticmethod
    def print_warning(message: str) -> None:
        """
        打印警告消息
        这个方法在终端中显示黄色的警告消息，带有警告图标

        Args:
            message (str): 要显示的警告消息文本
        """
        # 使用rich的标记语法，显示黄色文本和警告图标
        console.print(f"[{ModernCUI.COLORS['warning']}]{ModernCUI.ICONS['warning']} {message}[/{ModernCUI.COLORS['warning']}]")
    
    @staticmethod
    def print_info(message: str) -> None:
        """
        打印信息消息
        这个方法在终端中显示蓝色的信息消息，带有信息图标

        Args:
            message (str): 要显示的信息消息文本
        """
        # 使用rich的标记语法，显示蓝色文本和信息图标
        console.print(f"[{ModernCUI.COLORS['info']}]{ModernCUI.ICONS['info']} {message}[/{ModernCUI.COLORS['info']}]")
    
    @staticmethod
    def display_menu(menu_items: List[str], title: str = "菜单") -> int:
        """
        显示美化的菜单
        这个方法显示一个美化的菜单表格，让用户选择选项

        Args:
            menu_items (list): 菜单选项列表，例如["添加事件", "查看事件", "删除事件"]
            title (str): 菜单标题，显示在面板顶部

        Returns:
            int: 用户选择的选项索引（从0开始，0表示第一个选项）
        """
        # 创建一个表格对象，用于显示菜单选项
        table = Table(
            show_header=True,  # 显示表头
            header_style=f"bold {ModernCUI.COLORS['primary']}",  # 表头样式：粗体主色调
            box=box.ROUNDED,  # 使用圆角边框
            border_style=ModernCUI.COLORS['primary'],  # 边框颜色使用主色调
            padding=(0, 2)  # 内边距：上下0行，左右2个字符
        )
        # 添加"选项"列（显示编号），居中对齐，宽度8个字符
        table.add_column("选项", style=ModernCUI.COLORS['highlight'], width=8, justify="center")
        # 添加"功能"列（显示功能描述）
        table.add_column("功能", style=ModernCUI.COLORS['muted'])
        
        # 遍历菜单选项，为每个选项添加一行（编号从1开始）
        for i, item in enumerate(menu_items, 1):
            table.add_row(str(i), item)  # 添加行：编号和功能描述
        
        # 添加退出选项（使用红色显示，编号为选项数+1）
        table.add_row(
            f"[{ModernCUI.COLORS['error']}]{len(menu_items) + 1}[/{ModernCUI.COLORS['error']}]",  # 退出选项编号（红色）
            f"[{ModernCUI.COLORS['error']}]退出[/{ModernCUI.COLORS['error']}]"  # 退出选项文字（红色）
        )
        
        # 打印空行（用于间距）
        console.print()
        # 创建一个面板，包含表格
        console.print(Panel(
            table,  # 面板内容：表格
            title=f"[bold]{title}[/bold]",  # 面板标题（粗体）
            border_style=ModernCUI.COLORS['primary'],  # 边框颜色
            box=box.ROUNDED,  # 圆角边框
            padding=(0, 1)  # 内边距
        ))
        console.print()  # 打印空行
        
        # 无限循环，直到用户输入有效的选择
        while True:
            try:
                # 使用Prompt获取用户输入，默认值为退出选项的编号
                choice = Prompt.ask(
                    f"[{ModernCUI.COLORS['primary']}]请选择[/{ModernCUI.COLORS['primary']}]",  # 提示文本（主色调）
                    default=str(len(menu_items) + 1)  # 默认值：退出选项编号
                )
                # 将用户输入转换为整数
                choice_num = int(choice)
                # 检查输入是否在有效范围内（1到选项数+1）
                if 1 <= choice_num <= len(menu_items) + 1:
                    # 如果有效，返回0-based索引（用户输入1对应索引0）
                    return choice_num - 1  # 返回0-based索引
                # 如果超出范围，显示错误信息
                console.print(f"[{ModernCUI.COLORS['error']}]请输入1到{len(menu_items) + 1}之间的数字[/{ModernCUI.COLORS['error']}]")
            # 如果输入不是数字，捕获ValueError异常
            except ValueError:
                # 显示错误信息
                console.print(f"[{ModernCUI.COLORS['error']}]请输入有效的数字[/{ModernCUI.COLORS['error']}]")
            # 如果用户按Ctrl+C中断，捕获KeyboardInterrupt异常
            except KeyboardInterrupt:
                # 显示取消信息
                console.print(f"\n[{ModernCUI.COLORS['warning']}]操作已取消[/{ModernCUI.COLORS['warning']}]")
                # 返回退出选项的索引
                return len(menu_items)  # 返回退出选项
    
    @staticmethod
    def display_events(events: List[Any]) -> None:
        """显示美化的事件列表"""
        if not events:
            console.print(f"[{ModernCUI.COLORS['muted']}]没有找到任何事件[/{ModernCUI.COLORS['muted']}]")
            return
        
        console.print()
        console.print(f"[{ModernCUI.COLORS['info']}]共找到 {len(events)} 个事件[/{ModernCUI.COLORS['info']}]")
        console.print()
        
        for i, event in enumerate(events, 1):
            # 根据事件类型选择图标
            if hasattr(event, 'get_location'):  # Appointment
                icon = ModernCUI.ICONS['appointment']
                event_type = "[magenta]约会[/magenta]"
            elif hasattr(event, 'get_reminder_minutes'):  # Reminder
                icon = ModernCUI.ICONS['reminder']
                event_type = "[yellow]提醒[/yellow]"
            else:  # Event
                icon = ModernCUI.ICONS['event']
                event_type = "[cyan]事件[/cyan]"
            
            # 获取事件详情
            details = event.display_details()
            
            # 创建事件面板
            event_title = f"{icon} {event_type} - {event.get_title()}"
            event_panel = Panel(
                details,
                title=f"[bold]{event_title}[/bold]",
                subtitle=f"[dim]事件 {i}/{len(events)}[/dim]",
                border_style=ModernCUI.COLORS['primary'],
                box=box.ROUNDED,
                padding=(1, 2)
            )
            console.print(event_panel)
            console.print()
    
    @staticmethod
    def display_statistics(stats: dict) -> None:
        """显示美化的统计信息"""
        table = Table(
            show_header=True,
            header_style=f"bold {ModernCUI.COLORS['primary']}",
            box=box.ROUNDED,
            border_style=ModernCUI.COLORS['primary'],
            padding=(0, 2)
        )
        table.add_column("统计项", style=ModernCUI.COLORS['highlight'], width=20)
        table.add_column("数值", style=ModernCUI.COLORS['muted'], justify="right")
        
        table.add_row("总事件数", f"[bold]{stats['total']}[/bold]")
        table.add_row("  普通事件", str(stats['events']))
        table.add_row("  提醒", f"[yellow]{stats['reminders']}[/yellow]")
        table.add_row("  约会", f"[magenta]{stats['appointments']}[/magenta]")
        table.add_row("", "")  # 空行
        table.add_row("今日事件", f"[green]{stats['today']}[/green]")
        table.add_row("未来7天事件", f"[cyan]{stats['upcoming_7days']}[/cyan]")
        
        console.print()
        console.print(Panel(
            table,
            title="[bold]事件统计信息[/bold]",
            border_style=ModernCUI.COLORS['primary'],
            box=box.ROUNDED,
            padding=(0, 1)
        ))
        console.print()
    
    @staticmethod
    def display_reminders(reminders: List[str]) -> None:
        """显示美化的提醒列表"""
        if not reminders:
            return
        
        reminder_text = "\n".join([f"  • {reminder}" for reminder in reminders])
        console.print()
        console.print(Panel(
            reminder_text,
            title=f"[bold {ModernCUI.COLORS['warning']}]{ModernCUI.ICONS['warning']} 有事件需要提醒您[/bold {ModernCUI.COLORS['warning']}]",
            border_style=ModernCUI.COLORS['warning'],
            box=box.ROUNDED,
            padding=(1, 2)
        ))
        console.print()
    
    @staticmethod
    def display_tags(tags: List[str], title: str = "可用标签") -> None:
        """显示标签列表"""
        if not tags:
            console.print(f"[{ModernCUI.COLORS['muted']}]当前没有任何标签[/{ModernCUI.COLORS['muted']}]")
            return
        
        tags_text = "  ".join([f"[cyan][{ModernCUI.ICONS['tag']}]{tag}[/cyan]" for tag in tags])
        console.print()
        console.print(Panel(
            tags_text,
            title=f"[bold]{title}[/bold]",
            border_style=ModernCUI.COLORS['primary'],
            box=box.ROUNDED,
            padding=(1, 2)
        ))
        console.print()
    
    @staticmethod
    def display_categories(categories: List[str], title: str = "可用分类") -> None:
        """显示分类列表"""
        if not categories:
            console.print(f"[{ModernCUI.COLORS['muted']}]当前没有任何分类[/{ModernCUI.COLORS['muted']}]")
            return
        
        categories_text = "  ".join([f"[magenta][{ModernCUI.ICONS['category']}]{cat}[/magenta]" for cat in categories])
        console.print()
        console.print(Panel(
            categories_text,
            title=f"[bold]{title}[/bold]",
            border_style=ModernCUI.COLORS['primary'],
            box=box.ROUNDED,
            padding=(1, 2)
        ))
        console.print()
    
    @staticmethod
    def confirm_action(message: str = "确定要执行此操作吗?") -> bool:
        """美化的确认提示"""
        return Confirm.ask(f"[{ModernCUI.COLORS['warning']}]{message}[/{ModernCUI.COLORS['warning']}]")
    
    @staticmethod
    def get_input(prompt: str, default: Optional[str] = None) -> str:
        """美化的输入提示"""
        return Prompt.ask(
            f"[{ModernCUI.COLORS['primary']}]{prompt}[/{ModernCUI.COLORS['primary']}]",
            default=default
        )
    
    @staticmethod
    def print_separator() -> None:
        """打印分隔线"""
        console.print(f"[{ModernCUI.COLORS['muted']}]{'─' * 60}[/{ModernCUI.COLORS['muted']}]")
    
    @staticmethod
    def clear_screen() -> None:
        """清屏（跨平台）"""
        console.clear()
    
    @staticmethod
    def wait_for_enter(message: str = "按回车键继续...") -> None:
        """等待用户按回车"""
        console.print()
        Prompt.ask(f"[{ModernCUI.COLORS['muted']}]{message}[/{ModernCUI.COLORS['muted']}]", default="")