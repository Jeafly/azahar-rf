# Azahar Android 简体中文术语表

本表从 `tools/i18n/existing_zh.json` 提取既有译法；本批缺失文案中首次出现、且需要与后续批次保持一致的词条单独列在“本批补充约定”中。同一英文在不同 UI 上下文已有不同译法时，按上下文分别沿用。

## 一、既有术语（来自 existing_zh.json）

### 产品与平台

| English | 简体中文 | 参考 key |
| --- | --- | --- |
| Azahar | Azahar | app_notification_channel_description |
| 3DS | 3DS | app_notification_channel_description |
| New 3DS | New 3DS | new_3ds |
| HOME Menu | HOME 菜单 | home_menu |
| Amiibo | Amiibo | menu_emulation_amiibo |
| Artic Setup Tool | Artic 设置工具 | setup_tool_connect |
| Artic Base | Artic Base | artic_base |
| GPU | GPU | gpu_driver_manager |
| CPU JIT | CPU JIT | cpu_jit |
| SPIR-V | SPIR-V | spirv_shader_gen |
| GLSL | GLSL | spirv_shader_gen_description |
| PICA | PICA | spirv_shader_gen_description |
| LLE | LLE | lle_applets |
| CIA | CIA | install_cia_title |
| ROM | ROM | loader_error_file_not_found |
| DLC | DLC | game_context_open_dlc |
| FPS | FPS | emulation_show_fps |

### 通用界面

| English | 简体中文 | 参考 key |
| --- | --- | --- |
| Applications | 应用 | home_games |
| Application Folder(s) | 应用文件夹 | select_games_folder |
| User Folder | 用户文件夹 | select_citra_user_folder |
| User Directory | 用户目录 | select_which_user_directory_to_use |
| Data Folders | 数据文件夹 | select_emulator_data_folders |
| Game Folder/Directory | 游戏目录 | select_game_folder |
| Emulator | 模拟器 | app_notification_channel_description |
| Emulation | 模拟 | pause_emulation |
| Settings | 设置 | grid_menu_core_settings |
| Options | 选项 | home_options |
| General | 通用 | preferences_general |
| System | 系统 | preferences_system |
| Graphics | 图形 | preferences_graphics |
| Audio | 声音 | preferences_audio |
| Camera | 摄像头 | preferences_camera |
| Gamepad | 游戏手柄 | preferences_controls |
| Configure Controls | 控制设置 | emulation_configure_controls |
| Advanced | 高级选项 | advanced |
| Theme and Color | 主题和色彩 | preferences_theme |
| Layout | 布局 | preferences_layout |
| About | 关于 | about |
| Miscellaneous | 杂项 | miscellaneous |

### 权限与数据

| English | 简体中文 | 参考 key |
| --- | --- | --- |
| Permissions | 权限 | permissions |
| Grant Permission | 授予权限 | give_permission |
| Notifications | 通知 | app_notification_channel_description |
| Storage | 存储 | storage |
| Save Data | 存档数据 | game_context_open_save_dir |
| System Files | 系统文件 | setup_system_files |
| Log File | 日志文件 | share_log |
| Homebrew | 自制程序 | allow_plugin_loader_description |
| RPC Server | RPC 服务器 | enable_rpc_server |
| SD Card | SD 卡 | plugin_loader_description |
| Cheats | 金手指 | cheats |
| Save State | 保存存档 | emulation_save_state |
| Save States | 保存存档 | savestates |

### 控制器与按键

| English | 简体中文 | 参考 key |
| --- | --- | --- |
| Controller | 控制器 | use_artic_base_controller_description |
| Button | 按键 | generic_buttons |
| Hotkeys | 热键 | controller_hotkeys |
| D-Pad | 十字方向键 | controller_dpad |
| Circle Pad | 方向摇杆 | controller_circlepad |
| C-Stick | C 摇杆 | controller_c |
| Triggers | 双肩按键 | controller_triggers |
| Input Binding | 绑定输入 | input_binding |
| Bind | 绑定 | input_dialog_title |
| Turbo | 加速 | button_turbo |
| Input Device | 输入设备 | use_artic_base_controller_description |
| Analog Stick | 摇杆 | input_message_analog_only |
| Axis | 轴 | controller_dpad_axis |
| Swap Screens（按键） | 交换屏幕 | button_swap |
| Swap Screens（菜单） | 交换上下屏 | emulation_swap_screens |

### 图形与显示

| English | 简体中文 | 参考 key |
| --- | --- | --- |
| Renderer | 渲染器 | renderer |
| Graphics API | 图形 API | graphics_api |
| Internal Resolution | 内部分辨率 | internal_resolution |
| Resolution | 分辨率 | internal_resolution_description |
| Linear Filtering | 线性过滤 | linear_filtering |
| Texture | 纹理 | custom_textures |
| Texture Filter | 纹理滤镜 | texture_filter_name |
| Texture Sampling | 纹理采样 | texture_sampling_name |
| Shader | 着色器 | async_shaders |
| Hardware Shader | 硬件着色器 | hw_shaders |
| Asynchronous Shader Compilation | 异步着色器编译 | async_shaders |
| Disk Shader Cache | 磁盘着色器缓存 | use_disk_shader_cache |
| Shader JIT | 着色器 JIT | shader_jit |
| Accurate Multiplication | 精确乘法运算 | shaders_accurate_mul |
| V-Sync | 垂直同步 | vsync |
| Stereoscopic 3D | 立体 3D | render3d |
| Stereoscopy | 画面立体 | stereoscopy |
| Frame Rate | 帧率 | delay_render_thread_description |
| Frame Time | 帧生成时间 | performance_overlay_show_frametime |
| Stutter | 卡顿 | async_shaders_description |
| Graphic Glitch | 图形故障 | async_shaders_description |
| Screen | 屏幕 | internal_resolution_setting_auto |
| Top Screen | 上屏幕 | emulation_top_screen |
| Bottom Screen | 下屏幕 | emulation_bottom_screen |
| Background | 背景 | bg_color |
| Aspect Ratio | 宽高比 | emulation_aspect_ratio |
| Custom Layout | 自定义布局 | emulation_screen_layout_custom |
| Large Screen | 大屏幕 | emulation_screen_layout_largescreen |
| Screen Gap | 屏幕间隔 | screen_gap |
| Performance Overlay | 性能参数覆盖 | performance_overlay_options |
| Debug | 调试 | preferences_debug |
| Theme | 主题 | preferences_theme |
| Material You | Material You | material_you |

## 二、本批补充与定版约定

以下词条在既有中文中未出现，按既有界面风格统一确定，供本批及后续批次沿用；标记“已定版”的词条为确认后的最终译法。

| English | 简体中文 | 说明 |
| --- | --- | --- |
| Filesystem | 文件系统 | Android 权限名 |
| Filesystem Permission | 文件系统权限 | 权限提示 |
| Local Network Access | 本地网络访问 | Android 权限名 |
| Local Network Permission | 本地网络访问权限 | 权限提示 |
| Web API URL | Web API 地址 | 网络设置 |
| Network Token | 网络令牌 | 网络设置 |
| Public Room | 公共房间 | 网络功能 |
| User Data Directory | 用户数据目录 | 用户数据路径 |
| Per-Application Settings | 按应用设置 | 每款应用单独配置 |
| Region Free Patch | 无区域限制补丁 | 区域自由补丁 |
| Combo Button | 组合键 | 控制器与虚拟按键 |
| Left Stick | 左摇杆 | 游戏手柄 |
| Hotkey Enable | 热键启用 | 热键修饰键 |
| Vertical Axis | 垂直轴 | 摇杆轴 |
| Horizontal Axis | 水平轴 | 摇杆轴 |
| Controller Binding | 控制器绑定 | 输入映射 |
| Clear All Bindings | 清除所有绑定 | 输入映射操作 |
| Reset All Bindings to Global | 将所有绑定重置为全局绑定 | 输入映射操作 |
| Screen Upscaling | 画面放大 | 将低内部分辨率画面放大到显示尺寸 |
| Upscaling Sharpness | 放大锐度 | 画面放大锐化程度 |
| Supersampling | 超采样 | 高分辨率渲染后下采样 |
| Output Resolution | 输出分辨率 | 按显示分辨率比例绘制 |
| Integer Scaling | 整数缩放 | 整数倍放大 |
| Post-Processing Shader | 后处理着色器 | 屏幕后处理 |
| Stand-in Shaders | 替代着色器 | 已定版：等待正式着色器编译时使用 |
| GPU Timings | GPU 时序 | 模拟 3DS GPU 时序 |
| Automatic | 自动 | 选项 |
| None | 无 | 选项 |
| Off | 关闭 | 选项 |
| On | 开启 | 选项 |
| Light（upscaling） | 轻量 | 已定版：画面放大模式，区别于主题的“浅色” |
| Cubic（upscaling） | 三次插值 | 已定版：画面放大模式 |
| RetroArch | RetroArch | 专有名称 |
| libretro | libretro | 专有名称 |
| SGSR | SGSR | 专有名称 |
| Snapdragon Game Super Resolution | Snapdragon Game Super Resolution | 专有名称 |
| Vulkan | Vulkan | 专有名称 |
| OpenGL | OpenGL | 专有名称 |
| Qualcomm Adreno | Qualcomm Adreno | 专有名称 |
| Adreno | Adreno | 专有名称 |
| On-screen Controls | 屏幕虚拟按键 | 触屏虚拟控制 |

## 三、第 2 批补充术语

以下术语来自第 2 批文案；既有译法优先沿用 `existing_zh.json`，其余按统一界面风格确定。

| English | 简体中文 | 依据/说明 |
| --- | --- | --- |
| Mods | 模组 | 沿用 existing_zh.json：game_context_open_mods |
| Built-in Mods | 内置模组 | 模组分类 |
| External Mods | 外部模组 | 模组分类 |
| Mod Folder | 模组文件夹 | 模组管理 |
| RomFS | RomFS | 专有名称 |
| ExHeader | ExHeader | 专有名称/文件名 |
| LayeredFS | LayeredFS | 专有名称 |
| IPS / BPS | IPS / BPS | 补丁格式名 |
| Frame | 帧 | 帧率相关文案 |
| Duplicate Frame | 重复帧 | 帧呈现选项 |
| Input Latency | 输入延迟 | 沿用 existing_zh.json：vsync_description |
| Latency Mode | 延迟模式 | 延迟选项 |
| Auto Frame Delay | 自动帧延迟 | 延迟选项 |
| Run-Ahead | 提前运行 | 推测性提前运行并在输入变化时回滚 |
| Direct Front-Buffer | 直接前缓冲区 | 图形显示选项 |
| Dynamic Resolution | 动态分辨率 | 图形选项 |
| Bottom Screen Resolution | 下屏幕分辨率 | 沿用 Bottom Screen=下屏幕 |
| Side by Side | 并排屏幕 | 沿用 existing_zh.json：side_by_side |
| Anaglyph | 立体图形 | 沿用 existing_zh.json：anaglyph |
| Interlaced | 交错 | 沿用 existing_zh.json：interlaced |
| Swap Eyes | 交换左右眼 | 立体 3D 选项 |
| Native | 原生 | 沿用 existing_zh.json：internal_resolution_setting_1x |
| Native Code Execution | 原生代码执行 | CPU 执行选项 |
| Fast Interpreter | 快速解释器 | CPU 选项 |
| Legacy Interpreter | 旧版解释器 | CPU 选项 |
| Game Card Read Timing | 游戏卡带读取时序 | 核心选项 |
| Console Unique Data | 掌机独有数据 | 沿用 existing_zh.json：setup_system_files_preamble |
| Old 3DS | 老 3DS | 沿用 existing_zh.json：setup_system_files_o3ds |
| Cycle Layout | 循环切换布局 | 布局热键 |
| Global Value | 全局值 | 按应用设置 |
| ANGLE | ANGLE | 专有名称 |
| NCCH | NCCH | 专有名称 |
| ELF | ELF | 专有名称 |
| Cartridge Image | 卡带镜像 | 文件格式 |
| Installable Archive | 可安装归档文件 | 文件格式 |
| Homebrew Title | 自制程序 | 沿用 existing_zh.json：Homebrew=自制程序 |
| System Mode | 系统模式 | 加载器错误 |

## 四、第 3 批补充术语

以下术语来自第 3 批文案；既有译法优先沿用 `existing_zh.json` 及前两批约定，其余按统一界面风格确定。

| English | 简体中文 | 依据/说明 |
| --- | --- | --- |
| Secondary Display | 副显示屏 | 沿用 existing_zh.json：render_3d_which_display_secondary |
| Secondary Screen | 副屏幕 | 沿用 existing_zh.json：emulation_switch_secondary_layout_description |
| Opposite Screen | 对侧屏幕 | 副显示屏布局：显示与主屏幕相反的一块屏幕 |
| Emulation Quick Menu | 模拟快捷菜单 | 快捷菜单 |
| Savestate（名词） | 即时存档 | 统一规则：作名词时用「即时存档」（如 Savestate failed=即时存档失败）；作动作时保留「保存存档」 |
| Shader Cache | 着色器缓存 | 沿用 Disk Shader Cache=磁盘着色器缓存 |
| Graphics Driver | 图形驱动 | GPU 驱动相关文案 |
| Cartridge | 卡带 | 插入/弹出卡带 |
| Hitch | 卡顿 | 沿用 Stutter=卡顿 |
| Quicksave | 快速保存 | 沿用 existing_zh.json：emulation_quicksave |
| Compression | 压缩 | 文件压缩操作 |
| Decompression | 解压 | 文件解压操作 |
| Multiplayer | 多人游戏 | 沿用 Online multiplayer=在线多人游戏 |
| Room | 房间 | 多人游戏房间 |
| Host | 房主 | 多人游戏房间房主 |
| Ban | 封禁 | 房间管理 |
| Unban | 解除封禁 | 房间管理 |
| Kick | 踢出 | 房间管理 |
| Public Rooms | 公共房间 | 沿用 Public Room=公共房间 |
| Preferred Game(s) | 首选游戏 | 房间偏好设置 |
| No Preference | 无偏好 | 未指定首选游戏 |
| Update Channel | 更新通道 | 更新设置 |
| Stable | 稳定版 | 更新通道 |
| Prerelease | 预发布版 | 更新通道 |
| Release Candidate | 候选版本 | 更新提示 |
| Release Notes | 发行说明 | 更新对话框 |
| Update Available | 有可用更新 | 更新通知 |
| Check For Updates | 检查更新 | 更新操作 |
| Download and Install | 下载并安装 | 更新操作 |
| Later | 稍后 | 更新对话框按钮 |
| Try Again | 重试 | 更新失败按钮 |
| Console ID | 设备 ID | 沿用 existing_zh.json：console_id |
| MAC Address | MAC 地址 | 沿用 existing_zh.json：mac_address |
| North America / Europe / Korea | 北美 / 欧洲 / 韩国 | 区域选项 |
| Display | 显示屏 | 物理/外接显示屏，区别于 Screen=屏幕 |
| Hitch Overlay | 卡顿覆盖层 | 显示帧卡顿提示的覆盖层 |
| Moderation | 房间管理 | 多人游戏房间管理按钮 |
| Ban List | 封禁列表 | 房间管理列表标题 |
| Slot | 插槽 | 即时存档/快速保存槽位 |
| Build | 构建版本 | 软件构建 |
| Release | 正式版本 | 相对候选版本（release candidate）的正式发行版 |
| Next screen | 下一个界面 | 权限提示；与第 1 批 filesystem_permission_lost 修正保持一致 |
