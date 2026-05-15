# -*- coding: utf-8 -*-
# Personal_Itinerary_assistant/test_db_connection.py
# 数据库连接测试脚本

from DatabaseService import DatabaseService

if __name__ == "__main__":
    print("=" * 50)
    print("MySQL数据库连接测试")
    print("=" * 50)
    print("\n正在连接MySQL数据库...")
    print("配置信息:")
    print("  主机: localhost")
    print("  端口: 3306")
    print("  用户: root")
    print("  数据库: itinerary_db")
    print()
    
    try:
        db = DatabaseService()
        print("\n" + "=" * 50)
        print("✓ 数据库连接成功！")
        print("=" * 50)
        print("\n数据库结构:")
        print("  数据库名称: itinerary_db")
        print("  已创建以下表:")
        print("    - events (事件表)")
        print("    - event_tags (事件标签表)")
        print("    - reminders (提醒表)")
        print("    - appointments (约会表)")
        print("    - appointment_participants (参与者表)")
        print("\n数据库初始化完成！可以开始使用程序了。")
        print("=" * 50)
    except Exception as e:
        print("\n" + "=" * 50)
        print("✗ 连接失败")
        print("=" * 50)
        print(f"\n错误信息: {str(e)}")
        print("\n请检查:")
        print("  1. MySQL服务是否已启动")
        print("  2. 用户名和密码是否正确 (root/123456)")
        print("  3. 端口号是否正确 (3306)")
        print("  4. 是否已安装PyMySQL: pip install PyMySQL")
        print("=" * 50)
        import traceback
        traceback.print_exc()

