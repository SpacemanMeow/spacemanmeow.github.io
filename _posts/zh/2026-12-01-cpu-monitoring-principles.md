---
date: 2026-12-01 09:00:00 +0800
title: "CPU 监测原理深度解析：如何获取安卓 CPU 温度、频率与多核占用"
description: "CPU Monitor 监测原理指南：从热区传感器、cpufreq 到 Android Thermal API，讲清手机cpu温度、cpu温度监控与安卓cpu监控的数据链路、单位换算、误差来源和只读边界，并结合频率、多核、内存、电量与告警说明系统监测的正确用法，适合核对读数来源、热节流原因和报警阈值设置。"
layout: guide
image: /assets/images/covers/cpu-monitoring-principles.webp
app_icon: /assets/images/apps/cpu-monitor/icon.webp
tags: [CPU Monitor, CPU Temperature, Android]
lang: zh
last_modified_at: 2026-12-01
---

CPU 监测的本质，是把设备传感器与内核计数转换成用户看得懂的数字：温度来自热区与电池传感器，频率来自 cpufreq 策略，内存来自 Android 的 ActivityManager，告警与历史则是对这些读数的阈值判断和时间序列记录。手机cpu温度、cpu温度监控、多核cpu监控与系统监测看似相似，其实都是这套只读观测能力的不同切面。下面按官方文档讲清数据从哪里来、能说明什么、不能说明什么，不把监测工具包装成"一键降温"的魔法。

## Table of Contents

- [CPU 监测是什么：定义、边界与常见误解](#what-cpu-monitoring-is)
- [一条 CPU 温度读数经过哪些层](#temperature-reading-path)
- [温度数据来源：热区、皮肤温度与电池温度](#temperature-sources)
- [为什么游戏、导航或充电时更容易发热](#why-a-phone-heats-up)
- [频率与多核：为什么平均值会骗人](#frequency-and-multicore)
- [负载、内存与电量：温度之外的佐证](#load-memory-and-battery)
- [降频与热余量：从温度到性能变化](#throttling-and-headroom)
- [告警与历史记录：把连续读数变成可行动信息](#alerts-and-history)
- [悬浮窗与小组件：数据如何常驻屏幕](#overlay-and-widgets)
- [误差来源：为什么两台手机读数不同](#why-readings-differ)
- [如何判断一个 CPU 监测应用是否可信](#judging-a-cpu-monitor)
- [CPU Monitor 呈现了哪些读数](#what-cpu-monitor-shows)
- [常见问题](#faq)
- [术语速查](#glossary)
- [参考资料](#references)
- [延伸阅读](#further-reading)

## CPU 监测是什么：定义、边界与常见误解
{: #what-cpu-monitoring-is}

CPU 监测是一类只读观测能力：它读取处理器温度、频率、占用、内存与电池状态，再把数据展示为数字、曲线、浮窗或小组件。CPU 监测不修改系统设置、不直接降低 CPU 频率、也不清理后台进程；真正让温度下降的动作来自用户减少负载、停止充电、避开高温环境，或者系统自身的温控策略。先分清"看见温度"和"让温度下降"，再看工具能提供什么。

日常搜索里的 **cpu监测**、**安卓cpu监控**、**手机温度监控**、**系统监测**指向的是同一组能力，只是侧重点不同。看重热的人先找cpu温度监控；看重卡顿的人先找cpu频率监控与多核占用；想把 RAM、电池与处理器放在一起看的人，会搜cpu内存电池小组件安卓或系统监测。CPU Monitor 这类工具把分散的读数放在同一屏里，让人能在发热初期就判断该不该停手。

| 概念 | 定义 | 它不做什么 |
|---|---|---|
| CPU 温度监控 | 读取处理器或热区传感器报告的温度 | 不直接给芯片降温 |
| CPU 频率监控 | 读取当前运行频率或频率策略值 | 不代替系统调度器决定频率 |
| 多核 CPU 监控 | 分别展示各核心或各簇的频率与占用 | 不把一个核心的满载藏进平均值 |
| 系统监测 | 同时看 CPU、RAM、电池与存储等状态 | 不承诺"清理即加速" |
| 过热报警 | 当读数越过设定阈值时提醒用户 | 不自动改变充电或负载策略 |

看一个应用是否诚实，只要看它有没有说清读取对象、单位和来源；把"监测到 45°C"写成"已经降温到 45°C"，就是把观察当成了结果。

## 一条 CPU 温度读数经过哪些层
{: #temperature-reading-path}

安卓手机上的温度读数来自一条固定链路：传感器采样 → 内核热管理子系统 → sysfs 节点或系统服务 → Android 公共 API → 应用界面。链路越靠上，越容易读到；链路越靠底层，越需要系统权限。普通应用通常走公共 API；直接读取 `/sys/class/thermal/` 这类节点在量产设备上一般需要 root 或系统签名，不能作为普通应用的默认方案。

| 层级 | 典型位置 | 普通应用能否直接使用 |
|---|---|---|
| 硬件传感器 | SoC、电池或主板上的热敏元件 | 不能，需内核驱动读取 |
| 内核热区 | `/sys/class/thermal/thermal_zone*` | 通常不能，受权限限制 |
| Android 系统服务 | `PowerManager`、`BatteryManager` | 可以，通过官方 API |
| 应用层 | 数字、曲线、浮窗、小组件、报警 | 可以，决定如何呈现 |

Linux 内核文档把热区设备描述为带 `type` 与 `temp` 属性的对象，`temp` 的单位是毫摄氏度，也就是 1000 代表 1°C。底层读数常出现 `42000` 这样的整数，就是因为还没换算成摄氏度；换算后是 42°C。见 [Linux Generic Thermal Sysfs 文档](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)。

## 温度数据来源：热区、皮肤温度与电池温度
{: #temperature-sources}

CPU 温度监控里最容易混淆的，是把所有温度都叫成"CPU 温度"。手机里常见三类温度读数：SoC 附近的处理器热区、机身表面的皮肤温度，以及电池温度。它们互相关联，但不是同一个数字。游戏时 CPU 热区可能先升高；边充电边用时，电池温度可能先逼近警戒；机身摸起来烫，则更接近皮肤温度。

Android 官方 Thermal API 把热余量与皮肤温度等慢变化传感器联系起来，并指出读数过频会返回 `NaN`，建议不要超过每 10 秒调用一次。热本来就是慢变量，过度采样既无意义，也可能拿到无效值。详见 [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn) 与 [NDK Thermal 参考](https://developer.android.com/ndk/reference/group/thermal)。

电池温度走另一条公共通道。`BatteryManager.EXTRA_TEMPERATURE` 是 `ACTION_BATTERY_CHANGED` 广播里的整数 extras，官方将其描述为当前电池温度；AOSP Health HAL 从 `/sys/class/power_supply/*/temp` 读取电池温度，Linux sysfs ABI 将该值定义为十分之一摄氏度，因此应用层常见做法是把读数除以 10 后再显示。所以 `420` 通常表示 42.0°C。见 [Android BatteryManager](https://developer.android.com/reference/android/os/BatteryManager)、[AOSP Health 2.1 HAL](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=zh-cn) 与 [Linux power_supply sysfs ABI](https://docs.kernel.org/ABI/testing/sysfs-class-power)。

严谨的工具不会把电池温度冒充 CPU 温度，也不会把皮肤温度说成芯片内部温度。它会把每个读数标记来源：CPU/热区、电池、皮肤或其他传感器。来源清楚，曲线才有解释价值。

手机没有适用于所有机型的统一"正常 CPU 温度"。同一数字在热区、电池和皮肤传感器上含义不同，厂商的散热结构与系统策略也不同；Google 的 Pixel 安全指南把 0–35°C 列为最佳工作环境温度，并提醒 45°C 以上的环境暴露可能损伤设备，这说的是环境温度，不是 SoC 内部温度。与其套用跨机型数字，不如看来源、趋势和伴随症状。见 [Google Pixel 安全与监管指南](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)。

## 为什么游戏、导航或充电时更容易发热
{: #why-a-phone-heats-up}

发热通常是多种热源叠加的结果，很少能归咎于某一个"坏应用"。Google 官方帮助把视频通话、相机录制、媒体播放、长时间导航、热点共享、大量数据传输，以及在充电时运行高资源应用列为常见发热场景；阳光直射、炎热车内和通风不良环境会进一步削弱散热。见 [Google 官方发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)。

CPU/GPU 高负载把电能转成热量，电池在充放电时也会发热，屏幕高亮与无线通信持续工作同样贡献功耗。所以"边充电边打游戏"和"户外导航加无线充电"往往比单一任务更容易升温。监测工具能记录这种叠加过程，但降温还得靠停止高负载、断开电源、移到阴凉通风处、降低亮度，并在设备冷却后再恢复使用。

只看 CPU 温度曲线容易漏掉线索：如果升温从电池读数开始，充电策略更值得怀疑；如果频率先升后降，热节流可能已经介入；如果皮肤温度先上来，环境和握持方式可能是主因。把场景、来源和读数一起看，才能知道"热"从哪来、该动哪一环。

## 频率与多核：为什么平均值会骗人
{: #frequency-and-multicore}

CPU 频率监控看的是处理器跑得多快，而 CPU 温度监控看的是处理器有多热。两者常常一起变化，但不能互相替代：频率高会推高功耗与温度，温度到达阈值后系统又会降频，于是出现"温度还高、频率却掉下来"的现象。看到这种组合，多半是温控策略已经介入。

Linux cpufreq 子系统把 `scaling_cur_freq` 定义为某策略下 CPU 的当前频率，单位为 kHz；内核文档同时提醒，这个值多数情况下是缩放驱动向硬件请求的最后一个 P-state，未必等于此刻硬件真实运行的精确频率。所以频率读数也有边界，它不是示波器级别的瞬时真值。见 [Linux CPUFreq 文档](https://docs.kernel.org/admin-guide/pm/cpufreq.html)。

多核监控的价值在这里更清楚：现代手机常采用大小核或按簇调频的架构，一个策略可能覆盖多个核心。如果只显示一个平均值，某颗核心满载而另一颗空闲的状态会被抹平。分核心或分簇展示频率，才能看出系统是把任务放在高频大核，还是已经把负载挪到能效核心。对"监控cpu温度频率安卓"这类需求，温度曲线解释为什么会热，频率曲线解释性能为什么变化，两者要并列看。

## 负载、内存与电量：温度之外的佐证
{: #load-memory-and-battery}

温度曲线单独看容易误判。游戏卡顿可能是热降频，也可能是内存紧张或电量不足；CPU 监控如果能同时给出 RAM 与电池状态，就更容易定位原因。Android 的 `ActivityManager.MemoryInfo` 定义了 `totalMem`、`availMem`、`threshold`、`lowMemory` 等字段，其中 `availMem` 是系统可用内存，`threshold` 是系统开始视为低内存的阈值，`lowMemory` 是低内存布尔值。见 [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo) 与 [管理应用内存](https://developer.android.com/topic/performance/memory/manage-app-memory)。

这些字段说明一个常见误判：可用内存少不等于系统马上卡顿，空闲内存多也不等于性能充足。Android 会复用缓存与可回收内存，更值得看的是可用内存是否长期低于阈值、是否反复触发低内存状态。把内存、电量、CPU 温度与频率放在同一时间轴上，用户才能分辨"热了"与"卡了"是不是同一件事。

## 降频与热余量：从温度到性能变化
{: #throttling-and-headroom}

当热区温度接近厂商设定的阈值，系统会通过热管理策略限制性能，这就是常说的降频或热节流。Android Thermal API 用 `getThermalHeadroom` 描述设备离严重节流还有多远：返回值 0.0 表示没有节流，1.0 表示达到 `THERMAL_STATUS_SEVERE`。官方还定义了从 `NONE`、`LIGHT`、`MODERATE` 到 `SEVERE`、`CRITICAL`、`EMERGENCY`、`SHUTDOWN` 的状态序列，并提醒不同设备的散热设计不同，同样的温度不一定对应同样的余量。

热余量回答的是"还能撑多久"，温度回答的是"现在多热"。对长时间游戏、户外导航或移动热点共享来说，热余量往往比单个温度点更有预警价值。官方建议用 `addThermalStatusListener` 监听状态变化，并把高频轮询控制在合理范围；放到过热报警上，就是触发条件要明确、采样要克制、提醒要能落到动作。

## 告警与历史记录：把连续读数变成可行动信息
{: #alerts-and-history}

过热报警不是"大于某个数字就弹窗"这么简单。可靠的实现至少要考虑三个问题：阈值来自哪个传感器、读数抖动时如何避免反复提醒、报警之后用户能做什么。阈值若按电池温度设置，就不能拿 CPU 热区的数值去触发；读数在阈值附近上下波动时，需要迟滞区间或持续时间判断，否则会出现报警闪烁。

历史曲线把"现在"拉成"过程"。一次 42°C 可能只是刚开始游戏；连续 20 分钟上升则更值得停下检查负载、充电状态和环境温度。CPU Monitor 的温度与频率历史分析正是把这类时间序列留下来，让用户回看是什么触发了飙升。历史不需要每秒都记，过度记录反而会增加功耗并污染数据本身。

## 悬浮窗与小组件：数据如何常驻屏幕
{: #overlay-and-widgets}

cpu监控悬浮窗解决的是"游戏或导航时不想切出去看温度"的问题。安卓上悬浮窗通常依赖 `SYSTEM_ALERT_WINDOW` 权限，并使用 `TYPE_APPLICATION_OVERLAY` 窗口类型；这是用户可见的"显示在其他应用上方"授权，不是读取温度的必要权限。小组件则通过 `AppWidgetProvider` 与 `RemoteViews` 在主屏更新有限视图。两者都不是把整张页面贴到屏幕上，而是用低信息密度的视图持续显示少数关键数字。见 [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)。

这类常驻能力还受系统电源策略约束。Android 的应用待机分区会根据使用频率限制后台任务与闹钟；监控工具应当尊重这些限制，不要靠常驻唤醒维持最高刷新率。见 [Android 应用待机分区](https://developer.android.com/topic/performance/appstandby)。

常驻显示要节制。更新越频繁，唤醒与绘制开销越大，监控本身就可能成为额外热源。一个设计得当的cpu内存电池小组件安卓应当只显示温度、电量、内存等真正需要的字段，并在可见时更新、不可见时降频。[CPU Monitor 应用页](/zh/apps/cpu-monitor/) 展示了实时读数、浮窗与小组件如何围绕同一组数据组织，而不是把屏幕塞满指标。

## 误差来源：为什么两台手机读数不同
{: #why-readings-differ}

同一款应用、同一个房间、同一款游戏，两台手机读出的cpu温度监控数字可能不同。差异通常来自硬件与系统：传感器位置不同，热区命名不同，厂商校准不同，表面温度与芯片温度代表了不同对象。部分设备只开放少量热区，部分设备会提供多个热区与更细的冷却设备状态；应用能展示多少，取决于系统愿意给什么。

第二类误差来自单位与语义。底层 `temp` 常用毫摄氏度，电池整数常按十分之一摄氏度表达，频率 `scaling_cur_freq` 以 kHz 计且可能只是请求值。如果应用不标单位、不标来源，用户很容易把 420、42.0 与 42000 混为一谈。第三类误差来自采样节奏：读得太慢会错过尖峰，读得太快会浪费电量甚至拿到无效值。看清这些限制，比纠结小数点后两位更有用。

不同应用读数不一致时，按三步核对更可靠：先确认它们读的是不是同一个对象（CPU 热区、电池、皮肤或热余量），再确认单位（毫摄氏度、十分之一摄氏度、kHz/MHz），最后确认采样节奏（是否刚从休眠恢复、是否高频请求导致无效值）。如果这三项不同，两个数字没有直接可比性；如果三项一致，差异才可能来自传感器位置或厂商校准。

## 如何判断一个 CPU 监测应用是否可信
{: #judging-a-cpu-monitor}

判断 CPU Monitor 或任何安卓cpu监控工具是否可信，可以看四项：来源是否标清、单位是否正确、是否说明只读边界、是否有克制的更新策略。可信的工具会告诉你温度来自热区还是电池，频率单位是什么，报警阈值针对哪个读数；它不会宣称自己"一键降温"，也不会把系统降频说成自己的功劳。

评估时可以逐项对照：

- **来源标注**：界面或说明里能区分 CPU/热区、电池、皮肤温度。
- **单位正确**：温度按摄氏度展示，频率按 MHz/GHz 展示，换算逻辑一致。
- **只读边界**：明确不修改系统参数、不承诺清理进程带来降温。
- **多核视角**：分别显示核心或簇，而不是只给一个平均值。
- **历史与报警**：能回看趋势，报警不闪烁，触发条件可解释。
- **轻量更新**：浮窗与小组件在可见时更新，不把监控变成新热源。

按这些项看下来，系统监测比单一温度数字更有用：温度、频率、内存与电量在同一时间轴上，判断才有依据。

## CPU Monitor 呈现了哪些读数
{: #what-cpu-monitor-shows}

CPU Monitor 把这条链路压成几个日常可用的界面：实时 CPU 温度与频率、RAM 与电池、多核占用、状态栏与桌面浮窗、CPU/RAM/电池小组件、过热报警，以及温度与频率历史。它做的是读取、换算、展示与提醒，不替系统改变调度，也不宣称自己能让芯片变冷。

对应关系如下：

| 原理层 | CPU Monitor 的呈现 | 用户能得到什么 |
|---|---|---|
| 热区与电池传感器 | 实时 CPU/电池温度 | 区分发热来源 |
| cpufreq 频率策略 | 实时频率与多核列表 | 看见降频与核心差异 |
| ActivityManager 内存信息 | RAM 状态 | 判断卡顿是否伴随低内存 |
| 阈值与时间序列 | 过热报警、历史曲线 | 在受损前介入并回看诱因 |
| 浮窗与小组件 | 状态栏、桌面、主屏 | 游戏或导航时不切应用 |

基础监控只读、免费；更深的强力系统监控属于 Pro。常在户外、长时间游戏或边充电边用手机的人，更需要的不是一个漂亮数字，而是提前知道"什么时候该停一下"。应用细节见 [CPU Monitor 应用页](/zh/apps/cpu-monitor/)，术语定义见 [CPU Temperature Monitor 词条](/zh/glossary/what-is-a-cpu-temperature-monitor/)。

## 常见问题
{: #faq}

### CPU 监测会改变处理器频率吗？

不会。CPU 监测读取系统提供的温度、频率、内存与电池数据并展示；改变频率的是 Linux 内核的 cpufreq 调度与热管理策略。监测应用若宣称"一键降温"或"自动超频"，已经超出只读监测的边界。

Linux CPUFreq 文档定义的 `scaling_cur_freq` 是策略下的频率读数，Android Thermal API 提供热状态与热余量；两者都不是给应用使用的调频开关。见 [Linux CPUFreq 文档](https://docs.kernel.org/admin-guide/pm/cpufreq.html) 与 [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn)。

### CPU 温度多少算正常？

没有跨机型通用的正常 CPU 温度。先看读数来自 CPU 热区、电池还是皮肤传感器，再看趋势与伴随症状；Google 官方指南描述的是发热场景和自我保护行为，没有给所有安卓设备规定一条芯片温度线。

Google Pixel 安全指南把 0–35°C 列为最佳工作环境温度，并提醒 45°C 以上的环境暴露可能损伤设备；这说的是环境温度，不是 SoC 内部温度（[Google Pixel 安全与监管指南](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)）。使用时先记录自己设备在日常、游戏、充电三种场景下的基线，再看读数是否持续上升、是否伴随掉帧或充电变慢。

### 为什么打游戏、看视频或导航时手机会发热？

因为这些任务会同时提高 CPU/GPU、屏幕和无线通信的功耗，热量又会被充电与环境温度叠加。Google 官方帮助明确列出视频通话、相机录制、媒体播放、长时间导航和充电时运行高资源应用为常见发热场景。

[Google 官方发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans) 还建议远离阳光直射与高温车内，并降低亮度。如果升温只在特定应用出现，先检查该应用的持续前台活动；充电时也升温，先看电源连接与亮度；户外更明显，先避开直射阳光。

### 为什么待机时手机也会发热？

待机发热常见于后台数据传输、备份恢复、热点共享或异常应用持续占用资源；也可能来自阳光直射、高温环境或仍在充电。Google 官方帮助把数据传输、备份恢复和网络共享列为会让手机变暖的活动。

判断时先确认是否插着电源或放在高温处，再看耗电排行与网络活动，最后看 CPU 频率是否长期高于空闲状态（[Google 官方发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)）。屏幕熄灭并不等于设备处于低负载。

### 手机摸起来烫，就等于 CPU 温度高吗？

不等于。手感到的是机身表面温度，可能来自电池、屏幕、无线充电或环境热量；CPU 热区温度反映的是另一处热源。把皮肤温度、电池温度和热区温度混成一个数字，是误判的常见来源。

Android Thermal API 把热余量关联到皮肤温度等慢变化传感器，BatteryManager 提供电池温度 extras，Linux 热区文档定义 `temp` 属性；见 [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn)、[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) 与 [Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)。

### 为什么不同监测 App 显示的 CPU 温度不一样？

读数不一致，通常是读的对象、单位或采样节奏不同，而不是某一方算错。一个显示 CPU 热区，一个显示电池或皮肤；底层毫摄氏度、电池十分之一摄氏度与显示摄氏度也可能被混用。

Linux 热区文档把 `temp` 定义为毫摄氏度，BatteryManager 的 `EXTRA_TEMPERATURE` 是电池温度整数，PowerManager 文档说明热余量跟踪慢变化传感器且过频调用可能返回 `NaN`（[Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)、[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager)、[PowerManager](https://developer.android.com/reference/android/os/PowerManager)）。核对时先看来源标签和单位，再看采样间隔。

### 温度高就一定会卡顿或降频吗？

不一定。系统是否限制性能取决于热状态、热余量和厂商策略，而不是单个温度数字。Android 以 1.0 表示严重节流边界，读数可以超过 1.0，因此不能从温度直接推导性能结果。

AOSP 热缓解文档区分 `LIGHT`、`MODERATE`、`SEVERE` 等状态的不同策略，Google 帮助页也列出设备可能降低 CPU 性能、充电速度或关闭部分功能（[AOSP 热缓解](https://source.android.com/docs/core/power/thermal-mitigation?hl=zh-cn)、[Google 发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)）。温度高但帧率稳定，说明当前余量仍够；温度不高却卡顿，可能是 RAM、后台负载或电量限制。

### 一键降温或清理后台真的能降温吗？

监测类应用不能凭空降温，只能显示读数与提醒。要降温，还得停止高负载、断开电源、降低亮度、移开阳光直射和高温环境，具体限制由系统热管理执行。

Google 官方帮助建议停止资源占用高的功能、远离高温环境、降低亮度，并在过热时断开电源、停止使用直到冷却（[Google 官方发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)）。清理后台后温度下降，原因通常是负载减少，不是"清理"动作本身带来了制冷效果。

### CPU 监测本身会耗电吗？悬浮窗为什么更明显？

会，开销主要来自屏幕绘制与采样频率，不在读取 API 本身；悬浮窗需要持续绘制并更新数字，更新越频繁，唤醒与绘制次数越多。

Android 通过应用待机分区限制后台任务与闹钟频率，`TYPE_APPLICATION_OVERLAY` 也需要用户明确授权后才能在其它应用上方绘制（[Android 应用待机分区](https://developer.android.com/topic/performance/appstandby)、[TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)）。合理设置是可见时更新、不可见时降频，并只保留少数关键字段。

### CPU 监测需要 root 吗？

基于公共 API 的 CPU 监测不需要 root。Android 提供 Thermal API、BatteryManager、ActivityManager.MemoryInfo 等接口，应用可以在不修改系统的前提下读取热状态、电池与内存状态；直接读取 `/sys/class/thermal/` 等底层节点通常需要更高权限。

Android 提供 [Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn)、[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) 与 [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo) 等接口；判断工具是否稳妥，要看它是否清楚说明数据来源，而不是暗示必须绕开系统限制。

### 手机cpu温度和电池温度为什么不是同一个数？

因为二者来自不同传感器，代表不同对象。手机cpu温度通常来自 SoC 附近的热区，反映处理器附近的发热；电池温度来自电池接口，关系到充电效率与长期老化。游戏时 CPU 热区可能先升高，边充电边用时电池温度可能更值得关注。

[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) 提供电池温度 extras，[Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html) 定义热区温度属性，两者不可互换。只显示一个数字，就无法解释"手机烫但CPU不高"这类场景。

### cpu过热报警的阈值应该怎么设？

阈值应针对具体传感器，而不是拿一个通用数字套所有设备。电池温度报警要读电池接口，CPU 热区报警要读对应热区；观察几天正常使用曲线后，再在明显高于日常峰值、但仍留有处置时间的位置设置提醒，并配合迟滞或持续时间避免闪烁。

Android Thermal API 用热状态和热余量描述节流程度，没有规定统一摄氏度阈值；Google 帮助页列出的处置动作围绕负载、充电与环境（[Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn)、[Google 发热帮助页](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)）。报警之后要能落到动作：停止游戏、拔掉电源、移开阳光。

### 多核cpu监控为什么要看每一颗核心？

因为手机常采用大小核架构，系统会把任务分配到不同能力的核心。一个平均值可能掩盖某颗核心满载、其它核心空闲的情况，也会抹掉降频发生在哪一簇的信息。多核cpu监控分别列出核心或簇的频率与占用，才能解释性能变化。

Linux CPUFreq 以策略为单位管理频率，一个策略可覆盖多个 CPU（[Linux CPUFreq 文档](https://docs.kernel.org/admin-guide/pm/cpufreq.html)）。看平均值只能看到结果，分核心或分簇才能看到任务迁移与限频过程。

## 术语速查
{: #glossary}

| 术语 | 简明定义 |
|---|---|
| 热区（thermal zone） | 内核抽象出的一个温度监测区域，带类型与温度属性 |
| 皮肤温度 | 机身表面附近的温度，常由慢变化传感器估计 |
| 热余量（thermal headroom） | 设备距离严重热节流的归一化余量，0.0 到 1.0，读数可超过 1.0 |
| 热状态（thermal status） | 系统对当前热节流程度的枚举状态，从 `NONE` 到 `SHUTDOWN` |
| 热节流 / 降频 | 系统为控制发热而限制性能的行为 |
| cpufreq | Linux 内核的 CPU 频率调节子系统 |
| 多核监控 | 分别观察各核心或各簇的频率与占用 |
| 只读监测 | 只读取与展示数据，不修改系统调度或充电策略 |

## 参考资料
{: #references}

以下链接是文中定义与限制的官方文档；温度结论按来源、单位和状态区分，避免把不同传感器当成同一个数字。

- [Google 帮助：防止 Pixel 手机发热或发烫](https://support.google.com/googleplay/answer/3333708?hl=zh-Hans)
- [Google Pixel 安全与监管指南：环境温度与高温暴露](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)
- [Android Thermal API：热余量、热状态与调用频率限制](https://developer.android.com/games/optimize/adpf/thermal?hl=zh-cn)
- [Android PowerManager：热状态与热余量 API](https://developer.android.com/reference/android/os/PowerManager)
- [AOSP 热缓解：状态代码与建议用途](https://source.android.com/docs/core/power/thermal-mitigation?hl=zh-cn)
- [Android NDK Thermal API 参考](https://developer.android.com/ndk/reference/group/thermal)
- [Android BatteryManager：电池温度 extras 与充电状态](https://developer.android.com/reference/android/os/BatteryManager)
- [AOSP Health 2.1 HAL：电池温度 sysfs 接口](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=zh-cn)
- [Linux power_supply sysfs ABI：temp 为十分之一摄氏度](https://docs.kernel.org/ABI/testing/sysfs-class-power)
- [Android ActivityManager.MemoryInfo：可用内存与低内存阈值](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo)
- [Android 管理应用内存](https://developer.android.com/topic/performance/memory/manage-app-memory)
- [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android 应用待机分区](https://developer.android.com/topic/performance/appstandby)
- [Linux Generic Thermal Sysfs 驱动文档](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)
- [Linux CPUFreq 性能缩放文档](https://docs.kernel.org/admin-guide/pm/cpufreq.html)

## 延伸阅读
{: #further-reading}

- [CPU Temperature Monitor 词条](/zh/glossary/what-is-a-cpu-temperature-monitor/)
