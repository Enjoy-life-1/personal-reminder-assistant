# Personal_Itinerary_assistant/DatabaseService.py
# 这个文件定义了数据库服务类，负责事件数据的数据库存储和加载

import pymysql
from typing import List, Any, Optional
from datetime import datetime
from Event import Event
from Reminder import Reminder
from Appointment import Appointment


class DatabaseService:
    """
    数据库服务类，负责事件数据的保存和加载
    这个类封装了所有与数据库存储相关的操作
    """

    def __init__(self, host: str = "localhost", port: int = 3306, 
                 user: str = "root", password: str = "123456", 
                 database: str = "itinerary_db"):
        """
        初始化数据库服务
        
        Args:
            host (str): 数据库主机地址，默认为"localhost"
            port (int): 数据库端口，默认为3306
            user (str): 数据库用户名，默认为"root"
            password (str): 数据库密码，默认为"123456"
            database (str): 数据库名称，默认为"itinerary_db"
        """
        self.__host = host
        self.__port = port
        self.__user = user
        self.__password = password
        self.__database = database
        self.__ensure_database_exists()

    def __get_connection(self):
        """获取数据库连接"""
        return pymysql.connect(
            host=self.__host,
            port=self.__port,
            user=self.__user,
            password=self.__password,
            database=self.__database,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )

    def __ensure_database_exists(self) -> None:
        """确保数据库存在，如果不存在则创建"""
        try:
            conn = pymysql.connect(
                host=self.__host,
                port=self.__port,
                user=self.__user,
                password=self.__password,
                charset='utf8mb4'
            )
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.__database} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            conn.commit()
            cursor.close()
            conn.close()
            print(f"✓ 数据库 '{self.__database}' 创建成功或已存在")
            self.__create_tables()
        except pymysql.Error as e:
            print(f"创建数据库时出错: {str(e)}")
            raise

    def __create_tables(self) -> None:
        """创建数据库表"""
        conn = self.__get_connection()
        cursor = conn.cursor()
        
        try:
            # 创建events表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS events (
                    `事件ID` VARCHAR(36) PRIMARY KEY,
                    `标题` VARCHAR(255) NOT NULL,
                    `日期` VARCHAR(10) NOT NULL,
                    `时间` VARCHAR(5) NOT NULL,
                    `创建时间` DATETIME NOT NULL,
                    `类型` VARCHAR(50) NOT NULL,
                    `分类` VARCHAR(100) DEFAULT ''
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            # 创建event_tags表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS event_tags (
                    `标签ID` INT AUTO_INCREMENT PRIMARY KEY,
                    `事件ID` VARCHAR(36) NOT NULL,
                    `标签` VARCHAR(100) NOT NULL,
                    FOREIGN KEY (`事件ID`) REFERENCES events(`事件ID`) ON DELETE CASCADE,
                    UNIQUE KEY unique_event_tag (`事件ID`, `标签`)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            # 创建reminders表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reminders (
                    `事件ID` VARCHAR(36) PRIMARY KEY,
                    `提醒分钟数` INT NOT NULL DEFAULT 15,
                    FOREIGN KEY (`事件ID`) REFERENCES events(`事件ID`) ON DELETE CASCADE
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            # 创建appointments表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS appointments (
                    `事件ID` VARCHAR(36) PRIMARY KEY,
                    `地点` VARCHAR(255) NOT NULL,
                    FOREIGN KEY (`事件ID`) REFERENCES events(`事件ID`) ON DELETE CASCADE
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            # 创建appointment_participants表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS appointment_participants (
                    `参与者ID` INT AUTO_INCREMENT PRIMARY KEY,
                    `约会ID` VARCHAR(36) NOT NULL,
                    `参与者` VARCHAR(255) NOT NULL,
                    FOREIGN KEY (`约会ID`) REFERENCES appointments(`事件ID`) ON DELETE CASCADE
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            conn.commit()
            print("✓ 数据库表创建成功")
            print("  已创建表: events, event_tags, reminders, appointments, appointment_participants")
        except pymysql.Error as e:
            print(f"✗ 创建表时出错: {str(e)}")
            raise
        finally:
            cursor.close()
            conn.close()

    def save_events(self, events: List[Any]) -> bool:
        """
        保存事件到数据库
        
        Args:
            events (list): 事件对象列表
            
        Returns:
            bool: 保存成功返回True，否则返回False
        """
        conn = self.__get_connection()
        cursor = conn.cursor()
        
        try:
            # 清空所有表
            cursor.execute("DELETE FROM `appointment_participants`")
            cursor.execute("DELETE FROM `reminders`")
            cursor.execute("DELETE FROM `appointments`")
            cursor.execute("DELETE FROM `event_tags`")
            cursor.execute("DELETE FROM `events`")
            
            # 插入事件
            for event in events:
                event_dict = event.to_dict()
                
                # 插入基础事件信息
                cursor.execute("""
                    INSERT INTO events (`事件ID`, `标题`, `日期`, `时间`, `创建时间`, `类型`, `分类`)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (
                    event_dict["id"],
                    event_dict["title"],
                    event_dict["date"],
                    event_dict["time"],
                    datetime.fromisoformat(event_dict["created_at"]),
                    event_dict["type"],
                    event_dict.get("category", "")
                ))
                
                # 插入标签
                for tag in event_dict.get("tags", []):
                    cursor.execute("""
                        INSERT INTO event_tags (`事件ID`, `标签`)
                        VALUES (%s, %s)
                    """, (event_dict["id"], tag))
                
                # 如果是提醒类型，插入提醒信息
                if event_dict["type"] == "Reminder":
                    cursor.execute("""
                        INSERT INTO reminders (`事件ID`, `提醒分钟数`)
                        VALUES (%s, %s)
                    """, (event_dict["id"], event_dict.get("reminder_minutes", 15)))
                
                # 如果是约会类型，插入约会信息
                if event_dict["type"] == "Appointment":
                    cursor.execute("""
                        INSERT INTO appointments (`事件ID`, `地点`)
                        VALUES (%s, %s)
                    """, (event_dict["id"], event_dict.get("location", "")))
                    
                    # 插入参与者
                    for participant in event_dict.get("participants", []):
                        cursor.execute("""
                            INSERT INTO appointment_participants (`约会ID`, `参与者`)
                            VALUES (%s, %s)
                        """, (event_dict["id"], participant))
            
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            print(f"保存事件时出错: {str(e)}")
            return False
        finally:
            cursor.close()
            conn.close()

    def load_events(self) -> List[dict]:
        """
        从数据库加载事件
        
        Returns:
            list: 事件数据字典列表
        """
        conn = self.__get_connection()
        cursor = conn.cursor()
        
        try:
            # 查询所有事件
            cursor.execute("SELECT * FROM `events` ORDER BY `日期`, `时间`")
            events = cursor.fetchall()
            
            result = []
            for event in events:
                event_dict = {
                    "id": event["事件ID"],
                    "title": event["标题"],
                    "date": event["日期"],
                    "time": event["时间"],
                    "created_at": event["创建时间"].isoformat(),
                    "type": event["类型"],
                    "category": event["分类"] or ""
                }
                
                # 加载标签
                cursor.execute("SELECT `标签` FROM `event_tags` WHERE `事件ID` = %s", (event["事件ID"],))
                tags = [row["标签"] for row in cursor.fetchall()]
                event_dict["tags"] = tags
                
                # 如果是提醒类型，加载提醒信息
                if event["类型"] == "Reminder":
                    cursor.execute("SELECT `提醒分钟数` FROM `reminders` WHERE `事件ID` = %s", (event["事件ID"],))
                    reminder_row = cursor.fetchone()
                    if reminder_row:
                        event_dict["reminder_minutes"] = reminder_row["提醒分钟数"]
                
                # 如果是约会类型，加载约会信息
                if event["类型"] == "Appointment":
                    cursor.execute("SELECT `地点` FROM `appointments` WHERE `事件ID` = %s", (event["事件ID"],))
                    appointment_row = cursor.fetchone()
                    if appointment_row:
                        event_dict["location"] = appointment_row["地点"]
                    
                    # 加载参与者
                    cursor.execute("SELECT `参与者` FROM `appointment_participants` WHERE `约会ID` = %s", (event["事件ID"],))
                    participants = [row["参与者"] for row in cursor.fetchall()]
                    event_dict["participants"] = participants
                
                result.append(event_dict)
            
            return result
        except Exception as e:
            print(f"加载事件时出错: {str(e)}")
            return []
        finally:
            cursor.close()
            conn.close()

    def backup_events(self, backup_dir: str = "backups") -> bool:
        """
        备份事件数据到JSON文件
        
        Args:
            backup_dir (str): 备份目录名，默认为"backups"
            
        Returns:
            bool: 备份成功返回True，否则返回False
        """
        import json
        import os
        from datetime import datetime
        
        try:
            events_data = self.load_events()
            if not events_data:
                print("没有可备份的事件数据")
                return False
            
            if not os.path.exists(backup_dir):
                os.makedirs(backup_dir)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"events_{timestamp}.json"
            backup_path = os.path.join(backup_dir, backup_filename)
            
            with open(backup_path, "w", encoding="utf-8") as f:
                json.dump(events_data, f, ensure_ascii=False, indent=4)
            
            print(f"事件数据已备份到: {backup_path}")
            return True
        except Exception as e:
            print(f"备份事件时出错: {str(e)}")
            return False

