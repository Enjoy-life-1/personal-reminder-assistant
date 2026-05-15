# Personal_Itinerary_assistant/Helpers.py
# 这个文件定义了一些辅助函数，用于验证输入、获取用户输入等

# 导入datetime模块，用于处理日期和时间
from datetime import datetime
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import List, Any
# 导入美化界面的显示类，用于显示漂亮的提示信息
from CUIDisplay import ModernCUI


def validate_date(date_str: str) -> bool:
    """
    验证日期格式是否正确
    这是一个工具函数，用于检查日期字符串是否符合"YYYY-MM-DD"格式

    Args:
        date_str (str): 要验证的日期字符串，例如"2024-01-15"

    Returns:
        bool: 格式正确返回True，否则返回False
    """
    # 使用try-except捕获可能的错误
    try:
        # 尝试将字符串转换为日期对象，格式必须是"YYYY-MM-DD"
        datetime.strptime(date_str, "%Y-%m-%d")
        # 如果转换成功，说明格式正确，返回True
        return True
    # 如果转换失败（格式不正确），捕获ValueError异常
    except ValueError:
        # 返回False表示格式不正确
        return False


def validate_time(time_str: str) -> bool:
    """
    验证时间格式是否正确
    这是一个工具函数，用于检查时间字符串是否符合"HH:MM"格式

    Args:
        time_str (str): 要验证的时间字符串，例如"14:30"

    Returns:
        bool: 格式正确返回True，否则返回False
    """
    # 使用try-except捕获可能的错误
    try:
        # 尝试将字符串转换为时间对象，格式必须是"HH:MM"
        datetime.strptime(time_str, "%H:%M")
        # 如果转换成功，说明格式正确，返回True
        return True
    # 如果转换失败（格式不正确），捕获ValueError异常
    except ValueError:
        # 返回False表示格式不正确
        return False


def get_valid_date(prompt: str = "请输入日期 (YYYY-MM-DD)") -> str:
    """
    获取并验证用户输入的日期（使用美化界面）
    这个函数会循环提示用户输入日期，直到输入有效为止
    支持快捷输入：输入"today"、"今天"或"t"会自动使用今天的日期

    Args:
        prompt (str): 提示信息，告诉用户应该输入什么格式的日期

    Returns:
        str: 有效的日期字符串，格式为"YYYY-MM-DD"
    """
    # 获取今天的日期，格式化为"YYYY-MM-DD"（例如："2024-01-15"）
    today = datetime.now().strftime("%Y-%m-%d")
    # 获取今天的日期作为示例（用于错误提示）
    example_date = datetime.now().strftime("%Y-%m-%d")
    # 无限循环，直到用户输入有效的日期
    while True:
        # 使用美化界面获取用户输入，去除首尾空格
        date_str = ModernCUI.get_input(prompt, default="").strip()
        # 检查输入是否为空
        if not date_str:
            # 如果为空，显示错误信息
            ModernCUI.print_error("日期不能为空")
            # 继续循环，重新提示用户输入
            continue
        # 支持快捷输入：如果用户输入"today"、"今天"或"t"（不区分大小写）
        if date_str.lower() in ['today', '今天', 't']:
            # 返回今天的日期
            return today
        # 验证日期格式是否正确
        if validate_date(date_str):
            # 如果格式正确，返回日期字符串
            return date_str
        # 如果格式不正确，显示错误信息，提示正确的格式和示例
        ModernCUI.print_error(f"日期格式不正确，请使用YYYY-MM-DD格式，例如: {example_date}")


def get_valid_time(prompt: str = "请输入时间 (HH:MM)") -> str:
    """
    获取并验证用户输入的时间（使用美化界面）
    这个函数会循环提示用户输入时间，直到输入有效为止

    Args:
        prompt (str): 提示信息，告诉用户应该输入什么格式的时间

    Returns:
        str: 有效的时间字符串，格式为"HH:MM"
    """
    # 无限循环，直到用户输入有效的时间
    while True:
        # 使用美化界面获取用户输入，去除首尾空格
        time_str = ModernCUI.get_input(prompt, default="").strip()
        # 验证时间格式是否正确
        if validate_time(time_str):
            # 如果格式正确，返回时间字符串
            return time_str
        # 如果格式不正确，显示错误信息，提示正确的格式和示例
        ModernCUI.print_error("时间格式不正确，请使用HH:MM格式，例如: 18:30")


def display_events(events: List[Any]) -> None:
    """
    显示事件列表（使用美化界面）
    这个函数将事件列表传递给ModernCUI进行美化显示

    Args:
        events (list): 事件对象列表（可以是Event、Reminder、Appointment等对象）
    """
    # 调用ModernCUI的display_events方法，使用美化界面显示事件列表
    ModernCUI.display_events(events)


def confirm_action(prompt: str = "确定要执行此操作吗?") -> bool:
    """
    确认用户操作（使用美化界面）
    这个函数用于在用户执行重要操作前进行确认

    Args:
        prompt (str): 提示信息，告诉用户要确认什么操作

    Returns:
        bool: 用户确认返回True，否则返回False
    """
    # 调用ModernCUI的confirm_action方法，显示确认对话框
    return ModernCUI.confirm_action(prompt)


def display_menu(menu_items: List[str], title: str = "菜单") -> int:
    """
    显示菜单并获取用户选择（使用美化界面）
    这个函数显示一个美化的菜单，让用户选择选项

    Args:
        menu_items (list): 菜单选项列表，例如["添加事件", "查看事件", "删除事件"]
        title (str): 菜单标题，显示在菜单顶部

    Returns:
        int: 用户选择的选项索引（从0开始，0表示第一个选项）
    """
    # 调用ModernCUI的display_menu方法，显示美化菜单并获取用户选择
    return ModernCUI.display_menu(menu_items, title)


def get_tags_input(prompt: str = "请输入标签（用逗号分隔，直接回车跳过）") -> List[str]:
    """
    获取并处理用户输入的标签（使用美化界面）
    这个函数获取用户输入的标签，支持用逗号分隔多个标签，并自动去重和过滤空值

    Args:
        prompt (str): 提示信息，告诉用户如何输入标签

    Returns:
        list: 标签列表（已去重和过滤空值），例如["工作", "重要", "紧急"]
    """
    # 使用美化界面获取用户输入，去除首尾空格
    tags_str = ModernCUI.get_input(prompt, default="").strip()
    # 如果输入为空，返回空列表
    if not tags_str:
        return []
    
    # 按逗号分割字符串，去除每个标签的首尾空白，并过滤掉空字符串
    # 例如："工作, 重要, 紧急" -> ["工作", "重要", "紧急"]
    tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
    # 使用set去重（去除重复的标签），然后转换回列表
    # 例如：["工作", "重要", "工作"] -> ["工作", "重要"]
    return list(set(tags))


def get_category_input(prompt: str = "请输入分类（直接回车跳过）") -> str:
    """
    获取用户输入的分类（使用美化界面）
    这个函数获取用户输入的分类名称

    Args:
        prompt (str): 提示信息，告诉用户如何输入分类

    Returns:
        str: 分类字符串（已去除首尾空白），如果用户直接回车则返回空字符串
    """
    # 使用美化界面获取用户输入，去除首尾空格
    category = ModernCUI.get_input(prompt, default="").strip()
    # 返回分类字符串
    return category