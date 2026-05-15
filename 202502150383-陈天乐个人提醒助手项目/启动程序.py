# Personal_Itinerary_assistant/启动程序.py
# 这个文件是程序的启动入口，让用户选择使用图形界面还是命令行界面
"""
快速启动脚本 - 让用户选择使用GUI还是命令行版本
"""
# 导入系统模块，用于退出程序
import sys
# 导入操作系统模块，用于文件路径操作
import os
# 导入美化界面的显示类，用于显示漂亮的菜单和提示
from CUIDisplay import ModernCUI


def show_menu():
    """
    显示美化的启动菜单
    这个函数会显示一个菜单，让用户选择使用哪种界面
    """
    # 显示程序标题和副标题，让界面更美观
    ModernCUI.print_header("个人日程提醒助手", "Personal Itinerary Assistant")
    
    # 定义菜单选项列表，包含两个选项
    menu_items = [
        "图形界面版本 (推荐)",  # 第一个选项：图形界面，推荐使用
        "命令行版本",            # 第二个选项：命令行界面
    ]
    
    # 无限循环，直到用户做出选择
    while True:
        # 显示菜单并获取用户的选择（返回的是选项的索引，从0开始）
        choice = ModernCUI.display_menu(menu_items, "请选择运行模式")
        
        # 如果用户选择了第一个选项（索引0），即图形界面版本
        if choice == 0:  # 图形界面版本
            # 显示提示信息，告诉用户正在启动图形界面
            ModernCUI.print_info("正在启动图形界面版本...")
            # 使用try-except捕获可能的错误
            try:
                # 导入MainGUI模块（图形界面主程序）
                import MainGUI
                # 调用MainGUI模块的main函数，启动图形界面程序
                MainGUI.main()
            # 如果导入失败（比如文件不存在），捕获ImportError异常
            except ImportError as e:
                # 显示错误信息，告诉用户无法导入GUI模块
                ModernCUI.print_error(f"无法导入GUI模块 - {e}")
                # 提示用户检查文件是否都在当前目录
                ModernCUI.print_info("请确保所有文件都在当前目录中")
            # 如果发生其他类型的错误
            except Exception as e:
                # 显示错误信息
                ModernCUI.print_error(f"启动GUI时发生错误: {e}")
            # 跳出循环，不再显示菜单
            break
        
        # 如果用户选择了第二个选项（索引1），即命令行版本
        elif choice == 1:  # 命令行版本
            # 显示提示信息，告诉用户正在启动命令行版本
            ModernCUI.print_info("正在启动命令行版本...")
            # 使用try-except捕获可能的错误
            try:
                # 导入Main模块（命令行主程序）
                import Main
                # 调用Main模块的main函数，启动命令行程序
                Main.main()
            # 如果导入失败，捕获ImportError异常
            except ImportError as e:
                # 显示错误信息
                ModernCUI.print_error(f"无法导入主程序模块 - {e}")
                # 提示用户检查文件
                ModernCUI.print_info("请确保所有文件都在当前目录中")
            # 如果发生其他错误
            except Exception as e:
                # 显示错误信息
                ModernCUI.print_error(f"启动程序时发生错误: {e}")
            # 跳出循环
            break
        
        # 如果用户选择了退出选项（索引2）
        elif choice == 2:  # 退出
            # 显示告别信息
            ModernCUI.print_info("再见！")
            # 退出程序，返回状态码0表示正常退出
            sys.exit(0)


# 这是Python程序的入口点，当直接运行这个文件时，会执行下面的代码
if __name__ == "__main__":
    # 使用try-except捕获可能的错误
    try:
        # 调用show_menu函数，显示启动菜单
        show_menu()
    # 如果用户按Ctrl+C中断程序，捕获KeyboardInterrupt异常
    except KeyboardInterrupt:
        # 显示警告信息
        ModernCUI.print_warning("\n程序被用户中断")
        # 退出程序，返回状态码0
        sys.exit(0)
    # 如果发生其他类型的错误
    except Exception as e:
        # 显示错误信息
        ModernCUI.print_error(f"\n发生错误: {e}")
        # 退出程序，返回状态码1表示异常退出
        sys.exit(1)

