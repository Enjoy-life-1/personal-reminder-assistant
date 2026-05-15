# Personal_Itinerary_assistant/CalendarService.py
# 这个文件定义了日历服务类，负责管理和查询所有事件

# 导入datetime和timedelta，用于处理日期和时间计算
from datetime import datetime, timedelta
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import List, Optional, Any
# 导入事件基类
from Event import Event
# 导入提醒类
from Reminder import Reminder
# 导入约会类
from Appointment import Appointment


class CalendarService:
    """
    日历服务类，负责管理和查询所有事件
    这个类是事件管理的核心，提供了添加、删除、查询事件等功能
    """

    def __init__(self):
        """
        初始化日历服务，创建事件列表
        这是构造函数，创建日历服务对象时会自动调用这个方法
        """
        # 初始化事件列表（使用双下划线开头表示私有属性）
        # 这个列表存储所有的日程事件（Event、Reminder、Appointment等）
        self.__events: List[Event] = []  # 私有属性，存储所有事件

    def add_event(self, event: Event) -> bool:
        """
        添加事件到日历
        这个方法将一个新的事件添加到日历中

        Args:
            event (Event): 要添加的事件对象（可以是Event、Reminder或Appointment）

        Returns:
            bool: 添加成功返回True，如果事件已存在或类型不正确则返回False
        """
        # 检查事件是否是Event类型（包括其子类）且不在列表中（避免重复添加）
        if isinstance(event, Event) and event not in self.__events:
            # 如果验证通过，将事件添加到列表末尾
            self.__events.append(event)
            # 返回True表示添加成功
            return True
        # 如果验证失败，返回False
        return False

    def remove_event(self, event_id: str) -> bool:
        """
        根据ID移除事件
        这个方法通过事件ID从日历中删除一个事件

        Args:
            event_id (str): 要移除的事件的唯一ID

        Returns:
            bool: 移除成功返回True，如果找不到该ID的事件则返回False
        """
        # 遍历事件列表，使用enumerate获取索引和事件对象
        for i, event in enumerate(self.__events):
            # 检查当前事件的ID是否匹配要删除的ID
            if event.get_id() == event_id:
                # 如果匹配，使用del删除该索引位置的事件
                del self.__events[i]
                # 返回True表示删除成功
                return True
        # 如果遍历完所有事件都没找到匹配的ID，返回False
        return False

    def get_event_by_id(self, event_id: str) -> Optional[Event]:
        """
        根据ID获取事件
        这个方法通过事件ID查找并返回对应的事件对象

        Args:
            event_id (str): 要查找的事件的唯一ID

        Returns:
            Event: 找到的事件对象，如果找不到则返回None
        """
        # 遍历所有事件
        for event in self.__events:
            # 检查当前事件的ID是否匹配要查找的ID
            if event.get_id() == event_id:
                # 如果匹配，返回该事件对象
                return event
        # 如果遍历完所有事件都没找到匹配的ID，返回None
        return None

    def get_events_by_date(self, date: str) -> List[Event]:
        """
        根据日期获取事件
        这个方法返回指定日期的所有事件

        Args:
            date (str): 日期，格式为"YYYY-MM-DD"，例如"2024-01-15"

        Returns:
            list: 该日期的所有事件列表（可能为空）
        """
        # 使用列表推导式，筛选出日期匹配的所有事件
        # 遍历所有事件，检查每个事件的日期是否等于指定的日期
        return [event for event in self.__events if event.get_date() == date]

    def get_upcoming_events(self, days: int = 7) -> List[Event]:
        """
        获取未来几天内的事件
        这个方法返回从今天开始未来指定天数内的所有事件

        Args:
            days (int): 未来的天数，默认为7天（包括今天）

        Returns:
            list: 未来几天内的事件列表，按时间排序（早的在前面）
        """
        # 获取今天的日期（只包含年月日，不包含时分秒）
        today = datetime.now().date()
        # 初始化一个空列表，用于存储未来几天的事件
        upcoming: List[Event] = []

        # 遍历所有事件
        for event in self.__events:
            # 使用try-except捕获可能的日期格式错误
            try:
                # 将事件的日期字符串转换为日期对象
                event_date = datetime.strptime(event.get_date(), "%Y-%m-%d").date()
                # 检查事件日期是否在今天到未来指定天数之间（包括今天和未来第days天）
                if today <= event_date <= today + timedelta(days=days):
                    # 如果日期在范围内，添加到列表中
                    upcoming.append(event)
            # 如果日期格式不正确，跳过该事件
            except ValueError:
                continue

        # 按事件时间排序（使用lambda函数获取每个事件的完整时间，早的在前面）
        upcoming.sort(key=lambda x: x.get_datetime())
        # 返回排序后的事件列表
        return upcoming

    def get_all_events(self) -> List[Event]:
        """
        获取所有事件，按时间排序
        这个方法返回日历中的所有事件，按时间从早到晚排序

        Returns:
            list: 所有事件的列表，按时间排序
        """
        # 对事件列表进行排序，使用lambda函数获取每个事件的完整时间
        # 返回排序后的列表（不修改原列表，保护私有属性）
        sorted_events = sorted(self.__events, key=lambda x: x.get_datetime())
        # 返回排序后的事件列表
        return sorted_events

    def get_events_by_type(self, event_type: str) -> List[Event]:
        """
        根据类型获取事件
        这个方法返回指定类型的所有事件（如所有提醒、所有约会等）

        Args:
            event_type (str): 事件类型，如"Reminder"（提醒）、"Appointment"（约会）或"Event"（普通事件）

        Returns:
            list: 该类型的所有事件列表
        """
        # 使用列表推导式，筛选出类型匹配的所有事件
        # event.__class__.__name__获取事件的类名（如"Reminder"、"Appointment"等）
        return [event for event in self.__events if event.__class__.__name__ == event_type]

    def check_reminders(self) -> List[Reminder]:
        """
        检查当前需要提醒的事件
        这个方法检查所有提醒类型的事件，找出需要现在提醒的事件
        判断标准：提醒时间在当前时间前后5分钟内

        Returns:
            list: 需要提醒的事件列表
        """
        # 获取当前时间
        now = datetime.now()
        # 初始化一个空列表，用于存储需要提醒的事件
        reminders: List[Reminder] = []

        # 遍历所有事件
        for event in self.__events:
            # 检查事件是否是Reminder类型（提醒类型）
            if isinstance(event, Reminder):
                # 获取该提醒的提醒时间（事件时间减去提前的分钟数）
                reminder_time = event.get_reminder_time()
                # 如果提醒时间有效
                if reminder_time:
                    # 计算提醒时间与当前时间的差值（绝对值，单位：秒）
                    time_diff = abs((reminder_time - now).total_seconds())
                    # 如果时间差在5分钟内（300秒），说明需要提醒
                    if time_diff <= 300:  # 5分钟 = 300秒
                        # 添加到提醒列表
                        reminders.append(event)

        # 返回需要提醒的事件列表
        return reminders

    def load_events(self, events_data: List[dict]) -> None:
        """
        从数据加载事件
        这个方法从字典列表中恢复事件对象，用于从文件加载数据后重建事件

        Args:
            events_data (list): 事件数据字典列表，每个字典包含事件的所有信息
        """
        # 清空现有的事件列表
        self.__events = []
        # 遍历所有事件数据
        for data in events_data:
            # 获取事件类型（"Event"、"Reminder"或"Appointment"）
            event_type = data.get("type")
            # 使用try-except捕获可能的错误（如数据格式不正确）
            try:
                # 根据事件类型创建对应的事件对象
                if event_type == "Reminder":
                    # 创建提醒对象，使用get方法获取提前提醒分钟数，如果不存在则默认为15分钟
                    event = Reminder(
                        data["title"],  # 标题
                        data["date"],  # 日期
                        data["time"],  # 时间
                        data.get("reminder_minutes", 15)  # 提前提醒分钟数，默认15分钟
                    )
                elif event_type == "Appointment":
                    # 创建约会对象，使用get方法获取地点和参与者，如果不存在则使用默认值
                    event = Appointment(
                        data["title"],  # 标题
                        data["date"],  # 日期
                        data["time"],  # 时间
                        data.get("location", ""),  # 地点，默认空字符串
                        data.get("participants", [])  # 参与者列表，默认空列表
                    )
                elif event_type == "Event":
                    # 创建普通事件对象
                    event = Event(
                        data["title"],  # 标题
                        data["date"],  # 日期
                        data["time"]  # 时间
                    )
                else:
                    # 如果事件类型未知，跳过该事件
                    continue

                # 使用特殊方法恢复ID和创建时间（因为它们是私有属性，不能直接访问）
                # _Event__id是Python内部对私有属性__id的命名方式
                object.__setattr__(event, "_Event__id", data["id"])
                # 恢复创建时间，从ISO格式字符串转换为datetime对象
                object.__setattr__(event, "_Event__created_at", datetime.fromisoformat(data["created_at"]))
                
                # 恢复标签和分类（向后兼容：如果旧数据中没有这些字段，使用默认值）
                if "tags" in data:
                    # 如果数据中有标签，恢复标签
                    event.set_tags(data["tags"])
                else:
                    # 如果数据中没有标签，设置为空列表
                    event.set_tags([])  # 默认空列表
                
                if "category" in data:
                    # 如果数据中有分类，恢复分类
                    event.set_category(data["category"])
                else:
                    # 如果数据中没有分类，设置为空字符串
                    event.set_category("")  # 默认空字符串

                # 将恢复的事件添加到事件列表
                self.add_event(event)
            # 如果加载某个事件时出错，打印错误信息并跳过该事件
            except Exception as e:
                print(f"加载事件时出错: {str(e)}, 跳过该事件")

    def search_events(self, keyword: str) -> List[Event]:
        """
        根据关键词搜索事件（在标题、标签中搜索）
        这个方法在事件的标题和标签中搜索关键词，不区分大小写

        Args:
            keyword (str): 搜索关键词，例如"会议"、"工作"等

        Returns:
            list: 匹配的事件列表，按时间排序（早的在前面）
        """
        # 将关键词转换为小写，用于不区分大小写的搜索
        keyword_lower = keyword.lower()
        # 初始化一个空列表，用于存储匹配的事件
        matched = []
        # 遍历所有事件
        for event in self.__events:
            # 在标题中搜索：检查关键词是否在标题中（不区分大小写）
            if keyword_lower in event.get_title().lower():
                # 如果标题匹配，添加到匹配列表
                matched.append(event)
            # 在标签中搜索：检查关键词是否在任何标签中（不区分大小写）
            elif any(keyword_lower in tag.lower() for tag in event.get_tags()):
                # 如果标签匹配，添加到匹配列表
                matched.append(event)
        # 按事件时间排序（早的在前面）
        matched.sort(key=lambda x: x.get_datetime())
        # 返回匹配的事件列表
        return matched

    def get_events_by_tag(self, tag: str) -> List[Event]:
        """
        根据标签获取事件
        这个方法返回包含指定标签的所有事件

        Args:
            tag (str): 标签名称（不区分大小写），例如"工作"、"重要"等

        Returns:
            list: 包含该标签的所有事件列表，按时间排序（早的在前面）
        """
        # 将标签转换为小写，用于不区分大小写的匹配
        tag_lower = tag.lower()
        # 使用列表推导式，筛选出包含该标签的所有事件
        # any()函数检查事件的任何标签是否与指定标签匹配（不区分大小写）
        matched = [event for event in self.__events 
                  if any(tag_lower == t.lower() for t in event.get_tags())]
        # 按事件时间排序（早的在前面）
        matched.sort(key=lambda x: x.get_datetime())
        # 返回匹配的事件列表
        return matched

    def get_events_by_category(self, category: str) -> List[Event]:
        """
        根据分类获取事件
        这个方法返回属于指定分类的所有事件

        Args:
            category (str): 分类名称（不区分大小写），例如"工作"、"生活"等

        Returns:
            list: 该分类的所有事件列表，按时间排序（早的在前面）
        """
        # 将分类转换为小写，用于不区分大小写的匹配
        category_lower = category.lower()
        # 使用列表推导式，筛选出分类匹配的所有事件
        matched = [event for event in self.__events 
                  if event.get_category().lower() == category_lower]
        # 按事件时间排序（早的在前面）
        matched.sort(key=lambda x: x.get_datetime())
        # 返回匹配的事件列表
        return matched

    def get_all_tags(self) -> List[str]:
        """
        获取所有唯一标签
        这个方法返回所有事件中使用过的所有标签（去重）

        Returns:
            list: 所有事件的唯一标签列表，按字母顺序排序
        """
        # 使用set集合存储标签（自动去重）
        all_tags = set()
        # 遍历所有事件
        for event in self.__events:
            # 将事件的标签添加到集合中（update方法会添加多个元素）
            all_tags.update(event.get_tags())
        # 将集合转换为列表并排序，返回排序后的标签列表
        return sorted(list(all_tags))

    def get_all_categories(self) -> List[str]:
        """
        获取所有唯一分类
        这个方法返回所有事件中使用过的所有分类（去重，排除空分类）

        Returns:
            list: 所有事件的唯一分类列表，按字母顺序排序（排除空分类）
        """
        # 使用set集合存储分类（自动去重）
        all_categories = set()
        # 遍历所有事件
        for event in self.__events:
            # 获取事件的分类
            category = event.get_category()
            # 如果分类不为空，添加到集合中
            if category:
                all_categories.add(category)
        # 将集合转换为列表并排序，返回排序后的分类列表
        return sorted(list(all_categories))

    def get_statistics(self) -> dict:
        """
        获取事件统计信息
        这个方法统计各种事件的数量，用于显示概览信息

        Returns:
            dict: 包含统计信息的字典，包括：
                  - total: 总事件数
                  - events: 普通事件数
                  - reminders: 提醒数
                  - appointments: 约会数
                  - today: 今天的事件数
                  - upcoming_7days: 未来7天的事件数
        """
        # 统计总事件数
        total = len(self.__events)
        # 统计提醒类型的事件数（使用列表推导式和isinstance检查类型）
        reminders = len([e for e in self.__events if isinstance(e, Reminder)])
        # 统计约会类型的事件数
        appointments = len([e for e in self.__events if isinstance(e, Appointment)])
        # 计算普通事件数（总数减去提醒数和约会数）
        events = total - reminders - appointments

        # 统计未来7天的事件数（调用get_upcoming_events方法）
        upcoming_7days = len(self.get_upcoming_events(7))
        
        # 统计今天的事件数
        # 获取今天的日期字符串
        today = datetime.now().strftime("%Y-%m-%d")
        # 获取今天的所有事件并统计数量
        today_events = len(self.get_events_by_date(today))

        # 返回包含所有统计信息的字典
        return {
            "total": total,  # 总事件数
            "events": events,  # 普通事件数
            "reminders": reminders,  # 提醒数
            "appointments": appointments,  # 约会数
            "today": today_events,  # 今天的事件数
            "upcoming_7days": upcoming_7days  # 未来7天的事件数
        }

    def get_past_events(self, days: int = 7) -> List[Event]:
        """
        获取过去几天内的事件
        这个方法返回从今天往前推指定天数内的所有事件

        Args:
            days (int): 过去的天数，默认为7天（不包括今天）

        Returns:
            list: 过去几天内的事件列表，按时间排序（最近的在前）
        """
        # 获取今天的日期（只包含年月日，不包含时分秒）
        today = datetime.now().date()
        # 初始化一个空列表，用于存储过去几天的事件
        past: List[Event] = []

        # 遍历所有事件
        for event in self.__events:
            # 使用try-except捕获可能的日期格式错误
            try:
                # 将事件的日期字符串转换为日期对象
                event_date = datetime.strptime(event.get_date(), "%Y-%m-%d").date()
                # 检查事件日期是否在过去指定天数内（不包括今天）
                # today - timedelta(days=days) 是起始日期，today 是结束日期（不包括）
                if today - timedelta(days=days) <= event_date < today:
                    # 如果日期在范围内，添加到列表中
                    past.append(event)
            # 如果日期格式不正确，跳过该事件
            except ValueError:
                continue

        # 按事件时间排序（reverse=True表示降序，最近的在前）
        past.sort(key=lambda x: x.get_datetime(), reverse=True)
        # 返回排序后的事件列表
        return past