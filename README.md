# 个人日程提醒助手 - 设计图表

## 1. 类图（UML Class Diagram）

```mermaid
classDiagram
    class Event {
        -String __id
        -String __title
        -String __date
        -String __time
        -datetime __created_at
        -List~String~ __tags
        -String __category
        +__init__(title, date, time)
        +get_id() String
        +get_title() String
        +get_date() String
        +get_time() String
        +set_title(title)
        +set_date(date) bool
        +set_time(time) bool
        +get_tags() List~String~
        +set_tags(tags)
        +add_tag(tag) bool
        +remove_tag(tag) bool
        +get_category() String
        +set_category(category)
        +get_datetime() datetime
        +to_dict() dict
        +display_details() String
    }
    
    class Reminder {
        -int __reminder_minutes
        +__init__(title, date, time, reminder_minutes)
        +get_reminder_minutes() int
        +set_reminder_minutes(minutes) bool
        +get_reminder_time() datetime
        +to_dict() dict
        +display_details() String
    }
    
    class Appointment {
        -String __location
        -List~String~ __participants
        +__init__(title, date, time, location, participants)
        +get_location() String
        +set_location(location) bool
        +get_participants() List~String~
        +add_participant(participant) bool
        +remove_participant(participant) bool
        +to_dict() dict
        +display_details() String
    }
    
    class CalendarService {
        -List~Event~ __events
        +__init__()
        +add_event(event) bool
        +remove_event(event_id) bool
        +get_event_by_id(event_id) Event
        +get_all_events() List~Event~
        +get_events_by_date(date) List~Event~
        +get_upcoming_events(days) List~Event~
        +get_past_events(days) List~Event~
        +get_events_by_tag(tag) List~Event~
        +get_events_by_category(category) List~Event~
        +search_events(keyword) List~Event~
        +check_reminders() List~Reminder~
        +load_events(events_data)
        +get_all_tags() List~String~
        +get_all_categories() List~String~
        +get_statistics() dict
    }
    
    class DatabaseService {
        -String __host
        -int __port
        -String __user
        -String __password
        -String __database
        +__init__(host, port, user, password, database)
        -__get_connection()
        -__ensure_database_exists()
        -__create_tables()
        +save_events(events) bool
        +load_events() List~dict~
        +backup_events(backup_dir) bool
    }
    
    class StorageService {
        -String __filename
        +__init__(filename)
        -__ensure_directory_exists()
        +save_events(events) bool
        +load_events() List~dict~
        +backup_events(backup_dir) bool
    }
    
    class Main {
        +main()
        +check_reminders(calendar_service)
        +add_event_menu(calendar_service)
        +view_all_events(calendar_service)
        +view_events_by_date(calendar_service)
        +search_events(calendar_service)
        +modify_event(calendar_service)
        +delete_event(calendar_service)
    }
    
    class CalendarGUI {
        -CalendarService calendar_service
        -DatabaseService storage_service
        +__init__(root)
        +create_widgets()
        +load_data()
        +save_data()
        +refresh_event_list()
        +add_event()
        +edit_event()
        +delete_event()
        +search_events()
        +show_statistics()
    }
    
    Event <|-- Reminder
    Event <|-- Appointment
    CalendarService "1" *-- "*" Event : manages
    Main "1" --> "1" CalendarService : uses
    Main "1" --> "1" DatabaseService : uses
    CalendarGUI "1" --> "1" CalendarService : uses
    CalendarGUI "1" --> "1" DatabaseService : uses
    CalendarService ..> Event : creates
    DatabaseService ..> Event : stores
```

## 2. 系统架构图

```mermaid
graph TB
    subgraph "用户界面层"
        A[命令行界面<br/>Main.py]
        B[图形界面<br/>MainGUI.py]
    end
    
    subgraph "业务逻辑层"
        C[日历服务<br/>CalendarService]
        D[事件管理]
        E[查询筛选]
        F[统计功能]
    end
    
    subgraph "数据访问层"
        G[数据库服务<br/>DatabaseService]
        H[文件存储服务<br/>StorageService]
    end
    
    subgraph "数据模型层"
        I[事件基类<br/>Event]
        J[提醒类<br/>Reminder]
        K[约会类<br/>Appointment]
    end
    
    subgraph "数据存储"
        L[(MySQL数据库)]
        M[JSON文件]
    end
    
    A --> C
    B --> C
    C --> D
    C --> E
    C --> F
    C --> I
    C --> J
    C --> K
    G --> L
    H --> M
    C --> G
    C --> H
    I --> J
    I --> K
```

## 3. 数据库ER图

```mermaid
erDiagram
    EVENTS ||--o{ EVENT_TAGS : has
    EVENTS ||--o| REMINDERS : "may have"
    EVENTS ||--o| APPOINTMENTS : "may have"
    APPOINTMENTS ||--o{ APPOINTMENT_PARTICIPANTS : has
    
    EVENTS {
        string 事件ID PK
        string 标题
        string 日期
        string 时间
        datetime 创建时间
        string 类型
        string 分类
    }
    
    EVENT_TAGS {
        int 标签ID PK
        string 事件ID FK
        string 标签
    }
    
    REMINDERS {
        string 事件ID PK_FK
        int 提醒分钟数
    }
    
    APPOINTMENTS {
        string 事件ID PK_FK
        string 地点
    }
    
    APPOINTMENT_PARTICIPANTS {
        int 参与者ID PK
        string 约会ID FK
        string 参与者
    }
```

## 4. 功能模块图

```mermaid
graph LR
    subgraph "核心功能模块"
        A1[事件管理]
        A2[提醒功能]
        A3[约会管理]
        A4[标签分类]
    end
    
    subgraph "查询功能模块"
        B1[按日期查询]
        B2[按标签查询]
        B3[按分类查询]
        B4[关键词搜索]
        B5[时间范围查询]
    end
    
    subgraph "数据管理模块"
        C1[数据保存]
        C2[数据加载]
        C3[数据备份]
        C4[数据统计]
    end
    
    subgraph "界面模块"
        D1[命令行界面]
        D2[图形界面]
        D3[事件对话框]
        D4[统计面板]
    end
    
    A1 --> B1
    A1 --> B2
    A1 --> B3
    A1 --> B4
    A2 --> B5
    A3 --> B1
    A4 --> B2
    A4 --> B3
    A1 --> C1
    A1 --> C2
    C1 --> C3
    C1 --> C4
    D1 --> A1
    D2 --> A1
    D2 --> D3
    D2 --> D4
```

## 5. 数据流程图

```mermaid
flowchart TD
    Start([程序启动]) --> Load{加载数据}
    Load -->|成功| Init[初始化界面]
    Load -->|失败| Empty[空数据状态]
    
    Init --> Menu{选择操作}
    Empty --> Menu
    
    Menu -->|添加事件| Add[添加事件]
    Menu -->|查看事件| View[查看事件]
    Menu -->|修改事件| Modify[修改事件]
    Menu -->|删除事件| Delete[删除事件]
    Menu -->|搜索事件| Search[搜索事件]
    Menu -->|统计信息| Stats[显示统计]
    
    Add --> Validate{验证输入}
    Validate -->|有效| Create[创建事件对象]
    Validate -->|无效| Error[显示错误]
    Create --> Save[保存到数据库]
    Save --> Refresh[刷新界面]
    
    View --> Filter{应用筛选}
    Filter --> Display[显示事件列表]
    
    Modify --> Select[选择事件]
    Select --> Edit[编辑事件]
    Edit --> Validate
    
    Delete --> Confirm{确认删除}
    Confirm -->|是| Remove[删除事件]
    Confirm -->|否| Menu
    Remove --> Save
    
    Search --> Query[执行搜索]
    Query --> Display
    
    Stats --> Calc[计算统计]
    Calc --> Show[显示统计结果]
    
    Refresh --> Menu
    Display --> Menu
    Error --> Menu
    Show --> Menu
    
    Menu -->|退出| Exit([保存并退出])
```

## 6. 时序图 - 添加事件流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant GUI as 图形界面
    participant Dialog as 事件对话框
    participant Service as CalendarService
    participant DB as DatabaseService
    participant Event as Event对象
    
    User->>GUI: 点击"添加事件"
    GUI->>Dialog: 打开事件对话框
    User->>Dialog: 输入事件信息
    User->>Dialog: 点击"确定"
    Dialog->>Dialog: 验证输入
    Dialog->>Event: 创建Event对象
    Event-->>Dialog: 返回事件对象
    Dialog->>Service: add_event(event)
    Service->>Service: 添加到事件列表
    Service-->>Dialog: 返回成功
    Dialog->>GUI: 返回事件对象
    GUI->>DB: save_events(events)
    DB->>DB: 保存到MySQL
    DB-->>GUI: 保存成功
    GUI->>GUI: 刷新事件列表
    GUI-->>User: 显示成功消息
```

## 7. 部署架构图

```mermaid
graph TB
    subgraph "客户端"
        A[Python应用程序]
        B[启动脚本<br/>启动程序.py]
    end
    
    subgraph "应用层"
        C[Main.py<br/>命令行版本]
        D[MainGUI.py<br/>图形界面版本]
    end
    
    subgraph "服务层"
        E[CalendarService<br/>业务逻辑]
        F[DatabaseService<br/>数据访问]
    end
    
    subgraph "数据层"
        G[(MySQL数据库<br/>itinerary_db)]
        H[备份文件<br/>backups目录]
    end
    
    A --> B
    B --> C
    B --> D
    C --> E
    D --> E
    E --> F
    F --> G
    F --> H
```

## 8. 类关系详细图

```mermaid
graph TB
    subgraph "事件类层次结构"
        Event[Event<br/>事件基类]
        Reminder[Reminder<br/>提醒类]
        Appointment[Appointment<br/>约会类]
        
        Event -->|继承| Reminder
        Event -->|继承| Appointment
    end
    
    subgraph "服务类"
        CalendarService[CalendarService<br/>日历服务]
        DatabaseService[DatabaseService<br/>数据库服务]
        StorageService[StorageService<br/>文件存储服务]
    end
    
    subgraph "界面类"
        Main[Main<br/>命令行主程序]
        CalendarGUI[CalendarGUI<br/>图形界面]
        EventDialog[EventDialog<br/>事件对话框]
        ModernCUI[ModernCUI<br/>命令行美化]
    end
    
    CalendarService -->|管理| Event
    CalendarService -->|管理| Reminder
    CalendarService -->|管理| Appointment
    
    Main -->|使用| CalendarService
    Main -->|使用| DatabaseService
    Main -->|使用| ModernCUI
    
    CalendarGUI -->|使用| CalendarService
    CalendarGUI -->|使用| DatabaseService
    CalendarGUI -->|使用| EventDialog
    
    DatabaseService -->|存储| Event
    StorageService -->|存储| Event
```

---

## 图表说明

1. **类图**：展示所有类的结构、属性和方法，以及类之间的继承和依赖关系
2. **系统架构图**：展示系统的分层架构和模块间的关系
3. **数据库ER图**：展示数据库表结构和表之间的关系
4. **功能模块图**：展示系统的功能模块划分
5. **数据流程图**：展示程序执行的主要流程
6. **时序图**：展示添加事件的详细交互过程
7. **部署架构图**：展示系统的部署结构
8. **类关系详细图**：展示类之间的详细关系

这些图表可以帮助理解项目的整体设计、代码结构和数据流程。

