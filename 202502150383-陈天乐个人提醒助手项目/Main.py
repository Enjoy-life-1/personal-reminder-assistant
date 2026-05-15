# Personal_Itinerary_assistant/Main.py
# 这个文件是命令行版本的主程序，包含程序的主要逻辑和菜单系统

# 导入日历服务类，用于管理所有事件
from CalendarService import CalendarService
# 导入数据库服务类，用于保存和加载事件数据
from DatabaseService import DatabaseService
# 导入提醒类
from Reminder import Reminder
# 导入约会类
from Appointment import Appointment
# 导入事件基类
from Event import Event
# 导入辅助函数，用于输入验证、菜单显示等
from Helpers import (
    display_menu, display_events, get_valid_date, get_valid_time,
    confirm_action, get_tags_input, get_category_input
)
# 导入美化界面显示类
from CUIDisplay import ModernCUI
# 导入datetime模块，用于处理日期和时间
from datetime import datetime



def main() -> None:
    """
    主程序入口
    这是程序的入口函数，负责初始化、显示菜单和处理用户操作
    """
    # 显示美化的欢迎界面（标题和副标题）
    ModernCUI.print_header("欢迎使用个人日程提醒助手", "Personal Itinerary Assistant")

    # 初始化服务对象
    # 创建日历服务对象，用于管理所有事件
    calendar_service = CalendarService()
    # 创建数据库服务对象，用于保存和加载事件数据
    storage_service = DatabaseService()

    # 加载已保存的事件（从文件中读取之前保存的事件）
    try:
        # 从文件加载事件数据（返回字典列表）
        events_data = storage_service.load_events()
        # 如果加载到数据
        if events_data:
            # 将数据转换为事件对象并加载到日历服务中
            calendar_service.load_events(events_data)
            # 获取事件统计信息
            stats = calendar_service.get_statistics()
            # 显示成功加载的消息
            ModernCUI.print_success(f"成功加载 {len(events_data)} 个事件")
            # 如果有事件，显示统计信息
            if stats['total'] > 0:
                ModernCUI.print_info(f"今日事件: {stats['today']} 个 | 未来7天: {stats['upcoming_7days']} 个事件")
        else:
            # 如果没有数据，显示提示信息
            ModernCUI.print_info("没有找到已保存的事件")
    # 如果加载过程中发生错误，捕获异常
    except Exception as e:
        # 显示错误信息
        ModernCUI.print_error(f"加载事件时发生错误: {str(e)}")

    # 检查是否有需要提醒的事件（启动时检查）
    check_reminders(calendar_service)

    # 主菜单循环（无限循环，直到用户选择退出）
    while True:
        # 定义主菜单选项列表
        main_menu = [
            "添加新事件",  # 选项0：添加新事件
            "查看所有事件",  # 选项1：查看所有事件
            "查看特定日期的事件",  # 选项2：查看特定日期的事件
            "查看未来事件",  # 选项3：查看未来事件
            "查看过去事件",  # 选项4：查看过去事件
            "搜索事件",  # 选项5：搜索事件
            "按标签查看事件",  # 选项6：按标签查看事件
            "按分类查看事件",  # 选项7：按分类查看事件
            "事件统计",  # 选项8：事件统计
            "修改事件",  # 选项9：修改事件
            "删除事件",  # 选项10：删除事件
            "备份事件数据"  # 选项11：备份事件数据
        ]

        # 显示菜单并获取用户选择（返回选项索引，从0开始）
        choice = display_menu(main_menu, "主菜单")

        # 如果用户选择了退出选项（索引等于菜单项数量）
        if choice == len(main_menu):
            # 确认用户是否真的要退出
            if confirm_action("确定要退出程序吗? 所有更改将会自动保存"):
                # 保存事件到文件
                if storage_service.save_events(calendar_service.get_all_events()):
                    # 如果保存成功，显示成功消息
                    ModernCUI.print_success("事件已保存")
                # 显示告别信息
                ModernCUI.print_info("感谢使用，再见！")
                # 跳出循环，退出程序
                break

        # 根据用户选择执行相应的功能
        if choice == 0:  # 添加新事件
            add_event_menu(calendar_service)
        elif choice == 1:  # 查看所有事件
            view_all_events(calendar_service)
        elif choice == 2:  # 查看特定日期的事件
            view_events_by_date(calendar_service)
        elif choice == 3:  # 查看未来事件
            view_upcoming_events(calendar_service)
        elif choice == 4:  # 查看过去事件
            view_past_events(calendar_service)
        elif choice == 5:  # 搜索事件
            search_events(calendar_service)
        elif choice == 6:  # 按标签查看事件
            view_events_by_tag(calendar_service)
        elif choice == 7:  # 按分类查看事件
            view_events_by_category(calendar_service)
        elif choice == 8:  # 事件统计
            view_statistics(calendar_service)
        elif choice == 9:  # 修改事件
            modify_event(calendar_service)
        elif choice == 10:  # 删除事件
            delete_event(calendar_service)
        elif choice == 11:  # 备份事件数据
            storage_service.backup_events()

        # 每次操作后自动保存事件（确保数据不丢失）
        # 保存到数据库
        storage_service.save_events(calendar_service.get_all_events())
        # 同时保存到JSON文件作为备份
        from StorageService import StorageService
        json_storage = StorageService()
        json_storage.save_events(calendar_service.get_all_events())
        # 等待用户按回车键继续（让用户有时间查看结果）
        ModernCUI.wait_for_enter()


def check_reminders(calendar_service: CalendarService) -> None:
    """检查并显示需要提醒的事件"""
    reminders = calendar_service.check_reminders()
    if reminders:
        ModernCUI.display_reminders(reminders)


def add_event_menu(calendar_service: CalendarService) -> None:
    """添加事件的菜单"""
    event_types = [
        "普通事件",
        "提醒",
        "约会"
    ]

    choice = display_menu(event_types, "选择事件类型")

    # 返回主菜单
    if choice == len(event_types):
        return

    title = ModernCUI.get_input("请输入事件标题").strip()
    if not title:
        ModernCUI.print_error("事件标题不能为空")
        return

    date = get_valid_date()
    time = get_valid_time()

    try:
        if choice == 0:  # 普通事件
            event = Event(title, date, time)
        elif choice == 1:  # 提醒
            while True:
                try:
                    minutes = int(input("请输入提前提醒的分钟数: "))
                    if minutes >= 0:
                        break
                    print("请输入非负整数")
                except ValueError:
                    print("请输入有效的整数")
            event = Reminder(title, date, time, minutes)
        elif choice == 2:  # 约会
            location = input("请输入约会地点: ").strip()
            participants = []
            if confirm_action("是否要添加参与者? (y/n): "):
                while True:
                    participant = input("请输入参与者姓名 (输入空行结束): ").strip()
                    if not participant:
                        break
                    participants.append(participant)
            event = Appointment(title, date, time, location, participants)

        # 添加标签和分类
        tags = get_tags_input()
        if tags:
            event.set_tags(tags)
        
        category = get_category_input()
        if category:
            event.set_category(category)

        if calendar_service.add_event(event):
            ModernCUI.print_success(f"成功添加事件: {event}")
        else:
            ModernCUI.print_error("添加事件失败")
    except Exception as e:
        ModernCUI.print_error(f"添加事件时发生错误: {str(e)}")


def view_all_events(calendar_service: CalendarService) -> None:
    """查看所有事件"""
    events = calendar_service.get_all_events()
    ModernCUI.print_info("所有事件")
    display_events(events)


def view_events_by_date(calendar_service: CalendarService) -> None:
    """查看特定日期的事件"""
    date = get_valid_date("请输入要查询的日期 (YYYY-MM-DD)")
    events = calendar_service.get_events_by_date(date)
    ModernCUI.print_info(f"{date} 的事件")
    display_events(events)


def view_upcoming_events(calendar_service: CalendarService) -> None:
    """查看未来事件"""
    try:
        days_str = ModernCUI.get_input("请输入要查询未来几天的事件")
        days = int(days_str)
        if days <= 0:
            ModernCUI.print_error("请输入正整数")
            return
    except ValueError:
        ModernCUI.print_error("请输入有效的整数")
        return

    events = calendar_service.get_upcoming_events(days)
    ModernCUI.print_info(f"未来 {days} 天的事件")
    display_events(events)


def search_events(calendar_service: CalendarService) -> None:
    """搜索事件"""
    keyword = ModernCUI.get_input("请输入搜索关键词").strip()
    if not keyword:
        ModernCUI.print_error("搜索关键词不能为空")
        return

    events = calendar_service.search_events(keyword)
    ModernCUI.print_info(f"包含 '{keyword}' 的事件 (共 {len(events)} 个)")
    display_events(events)


def view_events_by_tag(calendar_service: CalendarService) -> None:
    """按标签查看事件"""
    all_tags = calendar_service.get_all_tags()
    if not all_tags:
        ModernCUI.print_info("当前没有任何标签")
        return
    
    ModernCUI.display_tags(all_tags)
    
    try:
        choice = ModernCUI.get_input("请输入标签名称或编号").strip()
        # 尝试作为编号处理
        if choice.isdigit():
            tag_index = int(choice) - 1
            if 0 <= tag_index < len(all_tags):
                tag = all_tags[tag_index]
            else:
                ModernCUI.print_error("无效的编号")
                return
        else:
            tag = choice
        
        events = calendar_service.get_events_by_tag(tag)
        ModernCUI.print_info(f"标签 '{tag}' 的事件 (共 {len(events)} 个)")
        display_events(events)
    except Exception as e:
        ModernCUI.print_error(f"查询时发生错误: {str(e)}")


def view_events_by_category(calendar_service: CalendarService) -> None:
    """按分类查看事件"""
    all_categories = calendar_service.get_all_categories()
    if not all_categories:
        ModernCUI.print_info("当前没有任何分类")
        return
    
    ModernCUI.display_categories(all_categories)
    
    try:
        choice = ModernCUI.get_input("请输入分类名称或编号").strip()
        # 尝试作为编号处理
        if choice.isdigit():
            category_index = int(choice) - 1
            if 0 <= category_index < len(all_categories):
                category = all_categories[category_index]
            else:
                ModernCUI.print_error("无效的编号")
                return
        else:
            category = choice
        
        events = calendar_service.get_events_by_category(category)
        ModernCUI.print_info(f"分类 '{category}' 的事件 (共 {len(events)} 个)")
        display_events(events)
    except Exception as e:
        ModernCUI.print_error(f"查询时发生错误: {str(e)}")


def view_past_events(calendar_service: CalendarService) -> None:
    """查看过去事件"""
    try:
        days_str = ModernCUI.get_input("请输入要查询过去几天的事件")
        days = int(days_str)
        if days <= 0:
            ModernCUI.print_error("请输入正整数")
            return
    except ValueError:
        ModernCUI.print_error("请输入有效的整数")
        return

    events = calendar_service.get_past_events(days)
    ModernCUI.print_info(f"过去 {days} 天的事件")
    display_events(events)


def view_statistics(calendar_service: CalendarService) -> None:
    """查看事件统计"""
    stats = calendar_service.get_statistics()
    ModernCUI.display_statistics(stats)


def modify_event(calendar_service: CalendarService) -> None:
    """修改事件"""
    events = calendar_service.get_all_events()
    if not events:
        ModernCUI.print_info("没有事件可以修改")
        return

    ModernCUI.print_info("请选择要修改的事件")
    from CUIDisplay import console
    for i, event in enumerate(events, 1):
        console.print(f"[{ModernCUI.COLORS['muted']}]{i}. {event}[/{ModernCUI.COLORS['muted']}]")

    try:
        choice_str = ModernCUI.get_input("请选择事件编号")
        choice = int(choice_str) - 1
        if 0 <= choice < len(events):
            event = events[choice]
            modify_event_details(event)
            ModernCUI.print_success("事件已更新")
        else:
            ModernCUI.print_error("无效的选择")
    except ValueError:
        ModernCUI.print_error("请输入有效的数字")


def modify_event_details(event: Event) -> None:
    """修改事件详情"""
    ModernCUI.print_info("修改事件 (按回车保留当前值)")

    # 修改标题
    current_title = event.get_title()
    new_title = ModernCUI.get_input(f"标题 ({current_title})", default="").strip()
    if new_title:
        event.set_title(new_title)

    # 修改日期
    current_date = event.get_date()
    new_date = ModernCUI.get_input(f"日期 ({current_date}) (YYYY-MM-DD, 回车跳过)", default="").strip()
    if new_date:
        while not event.set_date(new_date):
            ModernCUI.print_error("日期格式不正确，请使用YYYY-MM-DD格式")
            new_date = ModernCUI.get_input(f"日期 ({current_date}) (YYYY-MM-DD, 回车跳过)", default="").strip()
            if not new_date:
                break

    # 修改时间
    current_time = event.get_time()
    new_time = ModernCUI.get_input(f"时间 ({current_time}) (HH:MM, 回车跳过)", default="").strip()
    if new_time:
        while not event.set_time(new_time):
            ModernCUI.print_error("时间格式不正确，请使用HH:MM格式")
            new_time = ModernCUI.get_input(f"时间 ({current_time}) (HH:MM, 回车跳过)", default="").strip()
            if not new_time:
                break

    # 修改标签
    current_tags = event.get_tags()
    tags_str = ", ".join(current_tags) if current_tags else "无"
    new_tags = get_tags_input(f"标签 ({tags_str})")
    if new_tags:
        event.set_tags(new_tags)
    elif confirm_action("是否清空标签"):
        event.set_tags([])

    # 修改分类
    current_category = event.get_category()
    category_display = current_category if current_category else "无"
    new_category = get_category_input(f"分类 ({category_display})")
    if new_category:
        event.set_category(new_category)
    elif not new_category and current_category:
        if confirm_action("是否清空分类"):
            event.set_category("")

    # 根据事件类型修改特定属性
    if isinstance(event, Reminder):
        current_minutes = event.get_reminder_minutes()
        try:
            new_minutes = ModernCUI.get_input(f"提前提醒分钟数 ({current_minutes})", default="").strip()
            if new_minutes:
                event.set_reminder_minutes(int(new_minutes))
        except ValueError:
            ModernCUI.print_error("无效的数字，未更新提前提醒分钟数")

    elif isinstance(event, Appointment):
        current_location = event.get_location()
        new_location = ModernCUI.get_input(f"地点 ({current_location})", default="").strip()
        if new_location:
            event.set_location(new_location)

        if confirm_action("是否要修改参与者"):
            current_participants = event.get_participants()
            ModernCUI.print_info(f"当前参与者: {', '.join(current_participants) if current_participants else '无'}")

            # 清空现有参与者
            for participant in current_participants[:]:
                event.remove_participant(participant)

            # 添加新参与者
            ModernCUI.print_info("请输入新的参与者 (输入空行结束)")
            while True:
                participant = ModernCUI.get_input("- ", default="").strip()
                if not participant:
                    break
                event.add_participant(participant)


def delete_event(calendar_service: CalendarService) -> None:
    """删除事件"""
    events = calendar_service.get_all_events()
    if not events:
        ModernCUI.print_info("没有事件可以删除")
        return

    ModernCUI.print_info("请选择要删除的事件")
    for i, event in enumerate(events, 1):
        from CUIDisplay import console
        console.print(f"[{ModernCUI.COLORS['muted']}]{i}. {event}[/{ModernCUI.COLORS['muted']}]")

    try:
        choice_str = ModernCUI.get_input("请选择事件编号")
        choice = int(choice_str) - 1
        if 0 <= choice < len(events):
            event = events[choice]
            if confirm_action(f"确定要删除事件 '{event}' 吗"):
                if calendar_service.remove_event(event.get_id()):
                    ModernCUI.print_success("事件已删除")
                else:
                    ModernCUI.print_error("删除事件失败")
        else:
            ModernCUI.print_error("无效的选择")
    except ValueError:
        ModernCUI.print_error("请输入有效的数字")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        ModernCUI.print_warning("\n程序被用户中断")
    except Exception as e:
        ModernCUI.print_error(f"程序发生错误: {str(e)}")