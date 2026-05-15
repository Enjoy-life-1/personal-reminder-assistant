# Personal_Itinerary_assistant/Appointment.py
# 这个文件定义了约会类，用于需要与他人会面的事项

# 导入事件基类，约会类继承自Event类
from Event import Event
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import List, Optional


class Appointment(Event):
    """
    约会类，继承自事件类，用于需要与他人会面的事项
    这个类在Event类的基础上增加了地点和参与者信息
    """

    def __init__(self, title: str, date: str, time: str, location: str, participants: Optional[List[str]] = None):
        """
        初始化约会
        这是构造函数，创建约会对象时会自动调用这个方法

        Args:
            title (str): 约会标题，比如"与客户会面"、"团队聚餐"等
            date (str): 约会日期，格式为"YYYY-MM-DD"，比如"2024-01-15"
            time (str): 约会时间，格式为"HH:MM"，比如"14:30"
            location (str): 约会地点，比如"公司会议室"、"咖啡厅"等
            participants (list): 参与者列表，默认为空列表，可以包含多个参与者的姓名
        """
        # 调用父类（Event类）的构造函数，初始化基本属性（标题、日期、时间）
        super().__init__(title, date, time)
        # 保存约会地点（使用双下划线开头表示私有属性）
        self.__location = location  # 约会地点
        # 保存参与者列表，如果传入None则使用空列表
        self.__participants = participants or []  # 参与者列表

    # Getter和Setter方法（获取器和设置器方法，用于访问和修改私有属性）
    def get_location(self) -> str:
        """
        获取约会地点
        这是一个getter方法，用于获取私有属性__location的值

        Returns:
            str: 约会的地点
        """
        # 返回约会地点
        return self.__location

    def set_location(self, location: str) -> bool:
        """
        设置约会地点
        这是一个setter方法，用于设置私有属性__location的值

        Args:
            location (str): 新的约会地点

        Returns:
            bool: 总是返回True（设置成功）
        """
        # 更新约会地点
        self.__location = location
        # 返回True表示设置成功
        return True

    def get_participants(self) -> List[str]:
        """
        获取参与者列表
        这是一个getter方法，用于获取私有属性__participants的值

        Returns:
            List[str]: 参与者列表（返回副本，防止外部修改原列表）
        """
        # 返回参与者列表的副本（使用copy()方法，这样外部修改不会影响原列表）
        return self.__participants.copy()

    def add_participant(self, participant: str) -> bool:
        """
        添加参与者
        这个方法用于向约会添加一个新的参与者

        Args:
            participant (str): 要添加的参与者姓名

        Returns:
            bool: 添加成功返回True，如果参与者已存在或为空则返回False
        """
        # 检查参与者是否有效（不为空）且不在列表中（避免重复）
        if participant and participant not in self.__participants:
            # 如果有效且不存在，添加到参与者列表
            self.__participants.append(participant)
            # 返回True表示添加成功
            return True
        # 如果参与者无效或已存在，返回False
        return False

    def remove_participant(self, participant: str) -> bool:
        """
        移除参与者
        这个方法用于从约会中移除一个参与者

        Args:
            participant (str): 要移除的参与者姓名

        Returns:
            bool: 移除成功返回True，如果参与者不存在则返回False
        """
        # 检查参与者是否在列表中
        if participant in self.__participants:
            # 如果存在，从列表中移除
            self.__participants.remove(participant)
            # 返回True表示移除成功
            return True
        # 如果不存在，返回False
        return False

    def to_dict(self) -> dict:
        """
        将约会转换为字典，用于存储
        这个方法将约会对象转换为字典格式，方便保存到文件

        Returns:
            dict: 包含约会所有信息的字典
        """
        # 先调用父类的方法，获取基本事件信息（标题、日期、时间等）
        data = super().to_dict()
        # 添加约会特有的信息：地点
        data["location"] = self.__location
        # 添加约会特有的信息：参与者列表
        data["participants"] = self.__participants
        # 返回完整的字典
        return data

    def display_details(self) -> str:
        """
        显示约会的详细信息（重写父类方法，体现多态）
        这个方法返回约会的详细信息，包括父类信息和约会特有的信息

        Returns:
            str: 约会的详细信息字符串
        """
        # 先调用父类的方法，获取基本事件信息（标题、日期、时间、标签、分类等）
        details = super().display_details()
        # 处理参与者列表：如果有参与者，用逗号连接；如果没有，显示"无"
        participants = ", ".join(self.__participants) if self.__participants else "无"
        # 在基本信息的基础上，添加约会的特有信息：类型、地点、参与者
        return f"{details}\n类型: 约会\n地点: {self.__location}\n参与者: {participants}"