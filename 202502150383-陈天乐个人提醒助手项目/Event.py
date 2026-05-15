# Personal_Itinerary_assistant/Event.py
# 这个文件定义了事件基类，所有类型的日程事件都继承自这个类

# 导入datetime模块，用于处理日期和时间
from datetime import datetime
# 导入uuid模块，用于生成唯一的事件ID
import uuid
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import Optional, List


class Event:
    """事件基类，所有类型的日程事件都继承自此类"""

    def __init__(self, title: str, date: str, time: str):
        """
        初始化事件
        这是构造函数，创建事件对象时会自动调用这个方法

        Args:
            title (str): 事件标题，比如"开会"、"吃饭"等
            date (str): 事件日期，格式必须为"YYYY-MM-DD"，比如"2024-01-15"
            time (str): 事件时间，格式必须为"HH:MM"，比如"14:30"
        """
        # 验证输入是否有效：标题不能为空，日期和时间格式必须正确
        if not title or not self._validate_date(date) or not self._validate_time(time):
            # 如果验证失败，抛出异常，告诉用户输入有误
            raise ValueError("事件标题不能为空，日期格式必须为YYYY-MM-DD，时间格式必须为HH:MM")

        # 生成一个唯一的ID，用于区分不同的事件（使用UUID4算法生成随机ID）
        self.__id = str(uuid.uuid4())  # 私有属性，事件唯一标识
        # 保存事件标题（使用双下划线开头表示私有属性，外部不能直接访问）
        self.__title = title  # 私有属性，事件标题
        # 保存事件日期
        self.__date = date  # 私有属性，事件日期
        # 保存事件时间
        self.__time = time  # 私有属性，事件时间
        # 记录事件创建的时间（使用当前时间）
        self.__created_at = datetime.now()  # 私有属性，创建时间
        # 初始化标签列表（标签用于分类和搜索事件）
        self.__tags: List[str] = []  # 私有属性，事件标签列表
        # 初始化分类（分类用于对事件进行分组）
        self.__category: str = ""  # 私有属性，事件分类

    @staticmethod
    def _validate_date(date: str) -> bool:
        """
        验证日期格式是否正确
        这是一个静态方法，不需要创建对象就能调用

        Args:
            date (str): 要验证的日期字符串

        Returns:
            bool: 格式正确返回True，否则返回False
        """
        # 使用try-except捕获可能的错误
        try:
            # 尝试将字符串转换为日期对象，格式必须是"YYYY-MM-DD"
            datetime.strptime(date, "%Y-%m-%d")
            # 如果转换成功，说明格式正确
            return True
        # 如果转换失败（格式不正确），捕获ValueError异常
        except ValueError:
            # 返回False表示格式不正确
            return False

    @staticmethod
    def _validate_time(time: str) -> bool:
        """
        验证时间格式是否正确
        这是一个静态方法，不需要创建对象就能调用

        Args:
            time (str): 要验证的时间字符串

        Returns:
            bool: 格式正确返回True，否则返回False
        """
        # 使用try-except捕获可能的错误
        try:
            # 尝试将字符串转换为时间对象，格式必须是"HH:MM"
            datetime.strptime(time, "%H:%M")
            # 如果转换成功，说明格式正确
            return True
        # 如果转换失败，捕获ValueError异常
        except ValueError:
            # 返回False表示格式不正确
            return False

    # Getter方法（获取器方法，用于获取私有属性的值）
    def get_id(self) -> str:
        """
        获取事件ID
        这是一个getter方法，用于获取私有属性__id的值

        Returns:
            str: 事件的唯一ID
        """
        # 返回事件的ID
        return self.__id

    def get_title(self) -> str:
        """
        获取事件标题
        这是一个getter方法，用于获取私有属性__title的值

        Returns:
            str: 事件的标题
        """
        # 返回事件的标题
        return self.__title

    def get_date(self) -> str:
        """
        获取事件日期
        这是一个getter方法，用于获取私有属性__date的值

        Returns:
            str: 事件的日期
        """
        # 返回事件的日期
        return self.__date

    def get_time(self) -> str:
        """
        获取事件时间
        这是一个getter方法，用于获取私有属性__time的值

        Returns:
            str: 事件的时间
        """
        # 返回事件的时间
        return self.__time

    def get_created_at(self) -> datetime:
        """
        获取事件创建时间
        这是一个getter方法，用于获取私有属性__created_at的值

        Returns:
            datetime: 事件创建的时间对象
        """
        # 返回事件创建的时间
        return self.__created_at

    def get_tags(self) -> List[str]:
        """
        获取事件标签列表
        这是一个getter方法，用于获取私有属性__tags的值

        Returns:
            List[str]: 事件的标签列表（返回副本，防止外部修改原列表）
        """
        # 返回标签列表的副本（使用copy()方法，这样外部修改不会影响原列表）
        return self.__tags.copy()

    def set_tags(self, tags: List[str]) -> None:
        """
        设置事件标签列表
        这是一个setter方法，用于设置私有属性__tags的值

        Args:
            tags (List[str]): 新的标签列表
        """
        # 检查tags是否是列表类型
        if isinstance(tags, list):
            # 对标签进行处理：
            # 1. 去除每个标签的首尾空格
            # 2. 过滤掉空标签
            # 3. 使用set去重（去除重复的标签）
            # 4. 转换回列表
            self.__tags = list(set([tag.strip() for tag in tags if tag and tag.strip()]))

    def add_tag(self, tag: str) -> bool:
        """
        添加单个标签
        这个方法用于向事件添加一个新的标签

        Args:
            tag (str): 要添加的标签

        Returns:
            bool: 添加成功返回True，如果标签已存在或为空则返回False
        """
        # 检查标签是否有效（不为空且去除空格后不为空）
        if tag and tag.strip():
            # 去除标签首尾的空格
            tag_clean = tag.strip()
            # 检查标签是否已经存在（避免重复）
            if tag_clean not in self.__tags:
                # 如果不存在，添加到标签列表
                self.__tags.append(tag_clean)
                # 返回True表示添加成功
                return True
        # 如果标签无效或已存在，返回False
        return False

    def remove_tag(self, tag: str) -> bool:
        """
        移除单个标签
        这个方法用于从事件中移除一个标签

        Args:
            tag (str): 要移除的标签

        Returns:
            bool: 移除成功返回True，如果标签不存在则返回False
        """
        # 检查标签是否在列表中
        if tag in self.__tags:
            # 如果存在，从列表中移除
            self.__tags.remove(tag)
            # 返回True表示移除成功
            return True
        # 如果不存在，返回False
        return False

    def get_category(self) -> str:
        """
        获取事件分类
        这是一个getter方法，用于获取私有属性__category的值

        Returns:
            str: 事件的分类
        """
        # 返回事件的分类
        return self.__category

    def set_category(self, category: str) -> None:
        """
        设置事件分类
        这是一个setter方法，用于设置私有属性__category的值

        Args:
            category (str): 新的分类名称
        """
        # 如果分类不为空，去除首尾空格；如果为空，设置为空字符串
        self.__category = category.strip() if category else ""

    # Setter方法（设置器方法，用于设置私有属性的值）
    def set_title(self, title: str) -> None:
        """
        设置事件标题
        这是一个setter方法，用于设置私有属性__title的值

        Args:
            title (str): 新的事件标题
        """
        # 检查标题是否不为空
        if title:
            # 如果不为空，更新标题
            self.__title = title

    def set_date(self, date: str) -> bool:
        """
        设置事件日期
        这是一个setter方法，用于设置私有属性__date的值

        Args:
            date (str): 新的日期，格式必须为"YYYY-MM-DD"

        Returns:
            bool: 设置成功返回True，格式不正确返回False
        """
        # 验证日期格式是否正确
        if self._validate_date(date):
            # 如果格式正确，更新日期
            self.__date = date
            # 返回True表示设置成功
            return True
        # 如果格式不正确，返回False
        return False

    def set_time(self, time: str) -> bool:
        """
        设置事件时间
        这是一个setter方法，用于设置私有属性__time的值

        Args:
            time (str): 新的时间，格式必须为"HH:MM"

        Returns:
            bool: 设置成功返回True，格式不正确返回False
        """
        # 验证时间格式是否正确
        if self._validate_time(time):
            # 如果格式正确，更新时间
            self.__time = time
            # 返回True表示设置成功
            return True
        # 如果格式不正确，返回False
        return False

    def get_datetime(self) -> Optional[datetime]:
        """
        将日期和时间组合为datetime对象
        这个方法将字符串格式的日期和时间转换为Python的datetime对象

        Returns:
            Optional[datetime]: 成功转换返回datetime对象，失败返回None
        """
        # 使用try-except捕获可能的错误
        try:
            # 将日期和时间组合成字符串，格式为"YYYY-MM-DD HH:MM"
            # 然后转换为datetime对象
            return datetime.strptime(f"{self.__date} {self.__time}", "%Y-%m-%d %H:%M")
        # 如果转换失败，捕获ValueError异常
        except ValueError:
            # 返回None表示转换失败
            return None

    def to_dict(self) -> dict:
        """
        将事件转换为字典，用于存储
        这个方法将事件对象转换为字典格式，方便保存到文件

        Returns:
            dict: 包含事件所有信息的字典
        """
        # 返回一个字典，包含事件的所有信息
        return {
            "id": self.__id,  # 事件ID
            "title": self.__title,  # 事件标题
            "date": self.__date,  # 事件日期
            "time": self.__time,  # 事件时间
            "created_at": self.__created_at.isoformat(),  # 创建时间（转换为ISO格式字符串）
            "type": self.__class__.__name__,  # 事件类型（类名，如"Event"、"Reminder"等）
            "tags": self.__tags,  # 标签列表
            "category": self.__category  # 分类
        }

    def __str__(self) -> str:
        """
        返回事件的字符串表示
        这个方法定义了当使用print()或str()函数时，事件对象如何显示

        Returns:
            str: 事件的字符串表示，格式为"日期 时间 - 标题"
        """
        # 返回格式化的字符串，例如："2024-01-15 14:30 - 开会"
        return f"{self.__date} {self.__time} - {self.__title}"

    def display_details(self) -> str:
        """
        显示事件的详细信息（多态方法，将在子类中重写）
        这个方法返回事件的详细信息，子类可以重写这个方法以显示更多信息

        Returns:
            str: 事件的详细信息字符串
        """
        # 构建详细信息字符串，包含标题、日期和时间
        details = f"事件: {self.__title}\n日期: {self.__date}\n时间: {self.__time}"
        # 如果有分类，添加到详细信息中
        if self.__category:
            details += f"\n分类: {self.__category}"
        # 如果有标签，添加到详细信息中（用逗号连接）
        if self.__tags:
            details += f"\n标签: {', '.join(self.__tags)}"
        # 返回详细信息
        return details