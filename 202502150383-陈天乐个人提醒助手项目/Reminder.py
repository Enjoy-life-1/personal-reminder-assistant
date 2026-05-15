# Personal_Itinerary_assistant/Reminder.py
# 这个文件定义了提醒类，用于需要提前提醒的事项

# 导入事件基类，提醒类继承自Event类
from Event import Event
# 导入datetime和timedelta，用于处理日期和时间计算
from datetime import datetime, timedelta
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import Optional


class Reminder(Event):
    """
    提醒类，继承自事件类，用于需要提前提醒的事项
    这个类在Event类的基础上增加了提前提醒的功能
    """

    def __init__(self, title: str, date: str, time: str, reminder_minutes: int = 15):
        """
        初始化提醒
        这是构造函数，创建提醒对象时会自动调用这个方法

        Args:
            title (str): 提醒标题，比如"会议"、"生日"等
            date (str): 提醒日期，格式为"YYYY-MM-DD"，比如"2024-01-15"
            time (str): 提醒时间，格式为"HH:MM"，比如"14:30"
            reminder_minutes (int): 提前多少分钟提醒，默认15分钟（比如事件是14:30，提前15分钟就是14:15提醒）
        """
        # 调用父类（Event类）的构造函数，初始化基本属性（标题、日期、时间）
        super().__init__(title, date, time)
        # 保存提前提醒的分钟数（使用双下划线开头表示私有属性）
        self.__reminder_minutes = reminder_minutes  # 提前提醒的分钟数

    # Getter和Setter方法（获取器和设置器方法，用于访问和修改私有属性）
    def get_reminder_minutes(self) -> int:
        """
        获取提前提醒的分钟数
        这是一个getter方法，用于获取私有属性__reminder_minutes的值

        Returns:
            int: 提前提醒的分钟数
        """
        # 返回提前提醒的分钟数
        return self.__reminder_minutes

    def set_reminder_minutes(self, minutes: int) -> bool:
        """
        设置提前提醒的分钟数
        这是一个setter方法，用于设置私有属性__reminder_minutes的值

        Args:
            minutes (int): 新的提前提醒分钟数（必须是非负整数）

        Returns:
            bool: 设置成功返回True，如果输入无效则返回False
        """
        # 检查输入是否有效：必须是整数类型且大于等于0
        if isinstance(minutes, int) and minutes >= 0:
            # 如果有效，更新提前提醒的分钟数
            self.__reminder_minutes = minutes
            # 返回True表示设置成功
            return True
        # 如果无效，返回False
        return False

    def get_reminder_time(self) -> Optional[datetime]:
        """
        计算提醒时间（事件时间减去提前提醒的时间）
        这个方法计算应该在什么时候提醒用户（事件时间减去提前的分钟数）

        Returns:
            Optional[datetime]: 提醒时间，如果事件时间无效则返回None
        """
        # 获取事件的完整时间（日期+时间）
        event_datetime = self.get_datetime()
        # 如果事件时间有效
        if event_datetime:
            # 计算提醒时间：事件时间减去提前的分钟数
            # 例如：事件是14:30，提前15分钟，提醒时间就是14:15
            return event_datetime - timedelta(minutes=self.__reminder_minutes)
        # 如果事件时间无效，返回None
        return None

    def to_dict(self) -> dict:
        """
        将提醒转换为字典，用于存储
        这个方法将提醒对象转换为字典格式，方便保存到文件

        Returns:
            dict: 包含提醒所有信息的字典
        """
        # 先调用父类的方法，获取基本事件信息（标题、日期、时间等）
        data = super().to_dict()
        # 添加提醒特有的信息：提前提醒的分钟数
        data["reminder_minutes"] = self.__reminder_minutes
        # 返回完整的字典
        return data

    def display_details(self) -> str:
        """
        显示提醒的详细信息（重写父类方法，体现多态）
        这个方法返回提醒的详细信息，包括父类信息和提醒特有的信息

        Returns:
            str: 提醒的详细信息字符串
        """
        # 先调用父类的方法，获取基本事件信息（标题、日期、时间、标签、分类等）
        details = super().display_details()
        # 在基本信息的基础上，添加提醒的特有信息：类型和提前提醒的分钟数
        return f"{details}\n类型: 提醒\n提前 {self.__reminder_minutes} 分钟提醒"