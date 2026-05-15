# Personal_Itinerary_assistant/StorageService.py
# 这个文件定义了存储服务类，负责事件数据的保存和加载

# 导入json模块，用于将数据转换为JSON格式并保存到文件
import json
# 导入os模块，用于文件路径操作和目录创建
import os
# 导入datetime模块，用于生成备份文件的时间戳
from datetime import datetime
# 导入类型提示模块，用于标注函数参数和返回值的类型
from typing import List, Any, Optional


class StorageService:
    """
    存储服务类，负责事件数据的保存和加载
    这个类封装了所有与文件存储相关的操作
    """

    def __init__(self, filename: str = "events.json"):
        """
        初始化存储服务
        这是构造函数，创建存储服务对象时会自动调用这个方法

        Args:
            filename (str): 存储数据的文件名，默认为"events.json"
                           可以指定其他文件名，比如"my_events.json"
        """
        # 保存文件名（使用双下划线开头表示私有属性）
        self.__filename = filename
        # 确保存储文件所在的目录存在（如果目录不存在则创建）
        self.__ensure_directory_exists()

    def __ensure_directory_exists(self) -> None:
        """
        确保存储文件所在的目录存在
        这是一个私有方法，用于在保存文件前检查并创建目录
        """
        # 获取文件所在的目录路径（如果文件在根目录，则返回空字符串）
        directory = os.path.dirname(self.__filename)
        # 如果目录路径不为空且目录不存在
        if directory and not os.path.exists(directory):
            # 创建目录（包括所有父目录）
            os.makedirs(directory)

    def save_events(self, events: List[Any]) -> bool:
        """
        保存事件到文件
        这个方法将事件对象列表保存到JSON文件中

        Args:
            events (list): 事件对象列表（可以是Event、Reminder、Appointment等对象）

        Returns:
            bool: 保存成功返回True，否则返回False
        """
        # 使用try-except捕获可能的错误（比如文件权限问题、磁盘空间不足等）
        try:
            # 将每个事件对象转换为字典，生成字典列表
            # 使用列表推导式，对每个事件调用to_dict()方法
            events_data = [event.to_dict() for event in events]

            # 打开文件进行写入操作
            # "w"表示写入模式（如果文件存在则覆盖，不存在则创建）
            # encoding="utf-8"表示使用UTF-8编码，支持中文
            with open(self.__filename, "w", encoding="utf-8") as f:
                # 将字典列表写入JSON文件
                # ensure_ascii=False表示允许非ASCII字符（如中文）直接保存
                # indent=4表示使用4个空格缩进，让JSON文件更易读
                json.dump(events_data, f, ensure_ascii=False, indent=4)
            # 保存成功，返回True
            return True
        # 如果发生任何错误，捕获异常
        except Exception as e:
            # 打印错误信息，方便调试
            print(f"保存事件时出错: {str(e)}")
            # 返回False表示保存失败
            return False

    def load_events(self) -> List[dict]:
        """
        从文件加载事件
        这个方法从JSON文件中读取事件数据

        Returns:
            list: 事件数据字典列表，如果文件不存在或读取失败则返回空列表
        """
        # 使用try-except捕获可能的错误（比如文件不存在、JSON格式错误等）
        try:
            # 检查文件是否存在
            if not os.path.exists(self.__filename):
                # 如果文件不存在，返回空列表
                return []

            # 打开文件进行读取操作
            # "r"表示读取模式
            # encoding="utf-8"表示使用UTF-8编码读取
            with open(self.__filename, "r", encoding="utf-8") as f:
                # 从JSON文件中读取数据，转换为Python字典列表
                events_data = json.load(f)
            # 返回读取的数据
            return events_data
        # 如果发生任何错误，捕获异常
        except Exception as e:
            # 打印错误信息，方便调试
            print(f"加载事件时出错: {str(e)}")
            # 返回空列表表示加载失败
            return []

    def backup_events(self, backup_dir: str = "backups") -> bool:
        """
        备份事件数据
        这个方法将当前的事件数据文件复制到备份目录，文件名包含时间戳

        Args:
            backup_dir (str): 备份目录名，默认为"backups"
                             备份文件会保存在这个目录中

        Returns:
            bool: 备份成功返回True，否则返回False
        """
        # 使用try-except捕获可能的错误
        try:
            # 检查源文件是否存在
            if not os.path.exists(self.__filename):
                # 如果文件不存在，打印提示信息
                print("没有可备份的事件数据")
                # 返回False表示备份失败
                return False

            # 创建备份目录（如果目录不存在）
            if not os.path.exists(backup_dir):
                # 创建目录（包括所有父目录）
                os.makedirs(backup_dir)

            # 生成带时间戳的备份文件名
            # 获取当前时间，格式化为"YYYYMMDD_HHMMSS"（例如：20240115_143025）
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            # 获取源文件的基本文件名（不包含路径，例如："events.json"）
            filename = os.path.basename(self.__filename)
            # 分离文件名和扩展名（例如："events"和".json"）
            name, ext = os.path.splitext(filename)
            # 组合新的备份文件名（例如："events_20240115_143025.json"）
            backup_filename = f"{name}_{timestamp}{ext}"
            # 组合备份文件的完整路径（例如："backups/events_20240115_143025.json"）
            backup_path = os.path.join(backup_dir, backup_filename)

            # 复制文件（使用二进制模式，确保文件内容完全一致）
            # "rb"表示以二进制模式读取源文件
            # "wb"表示以二进制模式写入备份文件
            with open(self.__filename, "rb") as src, open(backup_path, "wb") as dst:
                # 读取源文件的全部内容并写入备份文件
                dst.write(src.read())

            # 打印备份成功的信息，显示备份文件的路径
            print(f"事件数据已备份到: {backup_path}")
            # 返回True表示备份成功
            return True
        # 如果发生任何错误，捕获异常
        except Exception as e:
            # 打印错误信息，方便调试
            print(f"备份事件时出错: {str(e)}")
            # 返回False表示备份失败
            return False