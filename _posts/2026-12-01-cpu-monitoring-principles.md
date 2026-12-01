---
date: 2026-12-01 09:00:00 +0800
title: "CPU Monitoring on Android: Temperature, Frequency and Cores"
description: "CPU monitoring on Android: thermal zones, cpufreq, Thermal API and battery sensors explained, with units and limits behind temperature, frequency and core data."
layout: guide
image: /assets/images/covers/cpu-monitoring-principles.webp
app_icon: /assets/images/apps/cpu-monitor/icon.webp
tags: [CPU Monitor, CPU Temperature, Android]
lang: en
last_modified_at: 2026-12-01
---

CPU monitoring turns sensor samples and kernel counters into numbers people can act on: temperature comes from thermal zones and the battery sensor, frequency from cpufreq policies, memory from Android's ActivityManager, while alerts and history are threshold checks and time-series records built on top. A CPU temperature monitor, a phone temperature monitor, a multicore CPU monitor and a system monitor are all views of the same read-only observation stack. This guide follows the official documentation to explain where readings come from, what they mean and where they stop being reliable, without dressing monitoring up as a one-tap cooling trick.

## Table of Contents

- [What CPU monitoring is](#what-cpu-monitoring-is)
- [How a CPU temperature reading travels](#temperature-reading-path)
- [Temperature sources: thermal zones, skin and battery](#temperature-sources)
- [Why gaming, navigation or charging adds heat](#why-a-phone-heats-up)
- [Frequency and multicore: why averages hide the story](#frequency-and-multicore)
- [Load, memory and battery: context beyond temperature](#load-memory-and-battery)
- [Throttling and thermal headroom](#throttling-and-headroom)
- [Alerts and history: turning readings into action](#alerts-and-history)
- [Overlays and widgets: keeping data on screen](#overlay-and-widgets)
- [Why two phones show different readings](#why-readings-differ)
- [How to judge a CPU monitoring app](#judging-a-cpu-monitor)
- [What CPU Monitor shows](#what-cpu-monitor-shows)
- [FAQ](#faq)
- [Glossary](#glossary)
- [References](#references)
- [Further reading](#further-reading)

## What CPU monitoring is: definition, limits and common mix-ups
{: #what-cpu-monitoring-is}

CPU monitoring is read-only observation. It reads processor temperature, frequency, usage, memory and battery state, then presents them as numbers, charts, overlays or widgets. It does not change system settings, lower CPU clocks or clear background apps. Cooling comes from reducing load, unplugging the charger, moving out of a hot environment or letting the system's own thermal policy work. Keep "seeing a temperature" separate from "making a device cooler" before judging what a tool can offer.

The phrases people search — cpu temperature monitor, android cpu monitor, phone temperature monitor and system monitor — point to the same capability from different angles. Heat-focused users look for CPU and battery temperature; users chasing stutter look for frequency and per-core load; users who want RAM and battery beside the processor look for a system monitor. CPU Monitor puts those scattered readings on one screen so a heat spike is visible before it becomes a problem.

| Concept | What it reads | What it does not do |
|---|---|---|
| CPU temperature monitoring | Temperature reported by the processor or a thermal zone | Cool the chip directly |
| CPU frequency monitoring | Current clock speed or policy frequency | Replace the system scheduler's frequency decisions |
| Multicore CPU monitoring | Per-core or per-cluster frequency and usage | Hide a saturated core inside an average |
| System monitoring | CPU, RAM, battery, storage and related states | Promise that "cleaning" makes a phone faster |
| Overheat alert | A warning when a selected reading crosses a set threshold | Change charging or load policy by itself |

An honest app tells you the object, unit and source of every number. Calling "measured 45°C" "cooled to 45°C" turns an observation into a result the app never produced.

## How a CPU temperature reading travels through Android
{: #temperature-reading-path}

On Android, a temperature reading usually follows a fixed chain: sensor sampling → kernel thermal subsystem → sysfs node or system service → Android public API → app interface. The higher up the chain, the easier a normal app can read it; the lower down, the more likely it needs root or a system signature. Public APIs are the default for a published app, while direct reads from `/sys/class/thermal/` are not a dependable option for ordinary users.

| Layer | Typical location | Can a normal app read it directly? |
|---|---|---|
| Hardware sensor | A thermistor on the SoC, battery or board | No; a kernel driver reads it first |
| Kernel thermal zone | `/sys/class/thermal/thermal_zone*` | Usually no; access is restricted |
| Android system service | `PowerManager`, `BatteryManager` | Yes, through official APIs |
| App layer | Numbers, charts, overlays, widgets, alerts | Yes; this layer decides how to present data |

The Linux kernel describes a thermal zone as a device with `type` and `temp` attributes, where `temp` is in millidegrees Celsius: 1000 means 1°C. A raw value such as `42000` has not been converted yet; after conversion it is 42°C. See the [Linux Generic Thermal Sysfs documentation](https://docs.kernel.org/driver-api/thermal/sysfs-api.html).

## Temperature sources: thermal zones, skin temperature and battery temperature
{: #temperature-sources}

The most common mix-up in CPU temperature monitoring is calling every temperature "CPU temperature". Phones expose at least three related but different readings: a processor thermal zone near the SoC, skin temperature near the surface and battery temperature. During gaming, the CPU zone may rise first; while charging and using the phone, the battery may approach its limit sooner; a shell that feels hot is closer to skin temperature.

Android's Thermal API ties thermal headroom and skin temperature to slow-changing sensors and warns that overly frequent calls can return `NaN`, recommending no more than one call every 10 seconds. Heat is a slow variable, so aggressive sampling adds no useful information and may even return invalid values. See the [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en) and the [NDK Thermal reference](https://developer.android.com/ndk/reference/group/thermal).

Battery temperature travels through a different public channel. `BatteryManager.EXTRA_TEMPERATURE` is an integer extra in the `ACTION_BATTERY_CHANGED` broadcast and is documented as the current battery temperature. AOSP Health HAL reads `/sys/class/power_supply/*/temp`, and the Linux power_supply sysfs ABI defines that value in tenths of a degree Celsius; apps therefore divide by 10 before displaying it. A value of `420` usually means 42.0°C. See [Android BatteryManager](https://developer.android.com/reference/android/os/BatteryManager), [AOSP Health 2.1 HAL](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=en) and the [Linux power_supply sysfs ABI](https://docs.kernel.org/ABI/testing/sysfs-class-power).

A careful tool does not present battery temperature as CPU temperature or skin temperature as the chip's internal temperature. It labels the source of each reading — CPU or thermal zone, battery, skin or another sensor — so a chart has something meaningful to explain.

There is no universal "normal CPU temperature" that applies to every phone. The same number means different things at a thermal zone, the battery and the skin sensor, and vendors differ in heatsink design and thermal policy. Google's Pixel safety guidance lists 0–35°C as the best ambient operating range and warns that exposure above 45°C can damage the device; that is ambient temperature, not SoC internal temperature. Source, trend and accompanying symptoms matter more than a cross-device number. See [Google Pixel safety and regulatory guidance](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA).

## Why gaming, navigation or charging adds heat
{: #why-a-phone-heats-up}

Heat usually comes from several sources at once, not from one "bad app". Google's help page lists video calls, camera recording, media playback, long navigation, hotspot sharing, large data transfers and resource-heavy apps while charging as common warm-up scenarios; direct sun, a hot car and poor ventilation make dissipation worse. See [Google's overheating help page](https://support.google.com/googleplay/answer/3333708?hl=en).

CPU and GPU load turns electrical power into heat, the battery warms while charging and discharging, and a bright screen or active radio adds more. That is why "gaming while charging" and "outdoor navigation with wireless charging" tend to run hotter than any single task. Monitoring can record the build-up, but cooling still means stopping the heavy load, unplugging, moving somewhere cool and shaded, lowering brightness and waiting before resuming.

A CPU temperature curve alone can miss the cause. If the battery reading climbs first, charging deserves a closer look; if frequency rises and then drops, thermal throttling has likely stepped in; if skin temperature rises first, sunlight and grip may be the main factors. Read the scenario, the source and the number together before deciding what to change.

## Frequency and multicore: why averages hide the story
{: #frequency-and-multicore}

CPU frequency monitoring shows how fast the processor is running; CPU temperature monitoring shows how hot it is. They often move together but cannot replace each other: high clocks increase power and heat, then heat pushes the system to cut clocks, producing the familiar "still hot, lower frequency" pattern. That combination usually means thermal policy has intervened.

The Linux cpufreq subsystem defines `scaling_cur_freq` as the current frequency for a policy in kHz, but the kernel documentation notes that it is often the last P-state requested by the scaling driver rather than the exact frequency the hardware is running at that instant. Frequency readings have limits too; they are not oscilloscope-grade truth. See the [Linux CPUFreq documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html).

Multicore monitoring is where this matters. Modern phones often use big and little cores or cluster-based clock policies, so one policy may cover several cores. A single average hides a saturated core sitting next to an idle one. Per-core or per-cluster frequency shows whether the system moved work to a high-frequency core or shifted it to an efficiency core. When you monitor CPU temperature and frequency on Android, the temperature curve explains why heat builds and the frequency curve explains why performance changes; read them side by side.

## Load, memory and battery: context beyond temperature
{: #load-memory-and-battery}

A temperature curve on its own is easy to misread. Game stutter can come from thermal throttling, memory pressure or a low battery, and an Android CPU monitor that also shows RAM and battery state makes the cause easier to find. `ActivityManager.MemoryInfo` defines `totalMem`, `availMem`, `threshold` and `lowMemory`; `availMem` is memory available to the system, `threshold` is the point where the system starts treating memory as low, and `lowMemory` is the low-memory flag. See [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo) and [Manage app memory](https://developer.android.com/topic/performance/memory/manage-app-memory).

These fields explain a common mistake: low available memory does not mean the phone will stutter immediately, and plenty of free memory does not guarantee performance. Android reuses cached and reclaimable memory, so the useful signal is whether available memory stays below the threshold or repeatedly triggers low-memory state. Putting memory, battery, CPU temperature and frequency on one timeline helps separate "hot" from "slow".

## Throttling and thermal headroom: from heat to performance
{: #throttling-and-headroom}

When a thermal zone approaches a vendor-set threshold, the system uses thermal management to limit performance. That is what people mean by throttling or thermal throttling. Android's Thermal API describes `getThermalHeadroom` as the distance from severe throttling: 0.0 means no throttling and 1.0 corresponds to `THERMAL_STATUS_SEVERE`. It also defines the sequence from `NONE`, `LIGHT` and `MODERATE` through `SEVERE`, `CRITICAL`, `EMERGENCY` and `SHUTDOWN`, and notes that different devices dissipate heat differently, so the same temperature does not imply the same headroom.

Thermal headroom answers "how much runway is left"; temperature answers "how hot is it now". For long gaming sessions, outdoor navigation or mobile hotspot sharing, headroom can be more useful than a single temperature point. Google recommends listening with `addThermalStatusListener` and keeping frequent polling reasonable. For an overheat alert, that means a clear trigger, restrained sampling and a warning the user can actually act on.

## Alerts and history: turning readings into action
{: #alerts-and-history}

An overheat alert is more than "show a popup above a number". A reliable implementation decides which sensor the threshold belongs to, how to avoid repeated alerts when readings wobble and what the user should do after being warned. A battery-temperature threshold should trigger on battery data, not on a CPU thermal zone; when a reading sits near the limit, hysteresis or a duration check prevents the alert from flickering on and off.

History turns a moment into a process. One 42°C reading may simply mean a game has just started, while a steady climb over 20 minutes is a better reason to check load, charging and ambient temperature. CPU Monitor's temperature and frequency history keeps that time series so users can see what triggered a spike. Logging every second is unnecessary and can add power draw while polluting the data with monitoring overhead.

## Overlays and widgets: keeping data on screen
{: #overlay-and-widgets}

A CPU monitoring floating window solves the problem of not wanting to leave a game or navigation app to check temperature. On Android, overlays normally use the `SYSTEM_ALERT_WINDOW` permission and the `TYPE_APPLICATION_OVERLAY` window type; that is a visible "display over other apps" grant, not a permission required to read temperature. Widgets use `AppWidgetProvider` and `RemoteViews` to update a compact view on the home screen. Neither approach pastes a whole page onto the screen: both show a few key numbers at low information density. See [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY).

These always-on views are still subject to system power policy. Android app standby buckets restrict background work and alarms according to usage patterns, and monitoring tools should respect those limits instead of holding wakelocks to maintain the highest refresh rate. See [Android app standby buckets](https://developer.android.com/topic/performance/appstandby).

Restraint matters. More frequent updates mean more wakeups and drawing work, and monitoring can become an extra heat source. A well-designed CPU, RAM and battery widget should show only the fields that are actually needed, refresh while visible and slow down when hidden. The [CPU Monitor app page](/apps/cpu-monitor/) shows how live readings, overlays and widgets are organized around the same data instead of filling the screen with metrics.

## Why two phones show different readings
{: #why-readings-differ}

The same app, room and game can produce different CPU temperature monitoring numbers on two phones. Differences usually come from hardware and system design: sensor placement, thermal zone naming, vendor calibration and whether a surface reading or a die reading is being shown. Some devices expose only a few thermal zones; others publish multiple zones and finer cooling-device states. An app can only show what the system is willing to provide.

The second source of error is units and meaning. Kernel `temp` values are often in millidegrees Celsius, battery values are usually in tenths of a degree and `scaling_cur_freq` is in kHz and may be a requested value. Without units and source labels, 420, 42.0 and 42000 are easy to confuse. The third source is sampling rhythm: too slow misses short spikes, too fast wastes power and may return invalid values. Those limits matter more than a second decimal place.

When two apps disagree, check three things in order: whether they read the same object — CPU thermal zone, battery, skin or thermal headroom — whether they use the same units, and whether they sample at a similar pace. If any of those differ, the numbers are not directly comparable. If all three match, remaining differences may come from sensor placement or vendor calibration.

## How to judge a CPU monitoring app
{: #judging-a-cpu-monitor}

To judge whether CPU Monitor or another Android CPU monitoring tool is trustworthy, check four things: clear source labels, correct units, a stated read-only boundary and restrained updates. A trustworthy tool tells you whether temperature came from a thermal zone or the battery, which unit frequency uses and which reading an alert threshold applies to. It does not promise one-tap cooling or take credit for system-driven throttling.

- **Source labels.** The interface or documentation distinguishes CPU or thermal zone, battery and skin temperature.
- **Correct units.** Temperature is shown in Celsius, frequency in MHz or GHz, and conversion is consistent.
- **Read-only boundary.** The app states that it does not change system parameters or claim that clearing processes cools the phone.
- **Multicore view.** Cores or clusters are shown separately instead of collapsing into one average.
- **History and alerts.** Trends can be reviewed, alerts do not flicker and triggers can be explained.
- **Light updates.** Overlays and widgets refresh while visible without becoming an extra heat source.

Judged this way, system monitoring is more useful than a single temperature number: temperature, frequency, memory and battery on one timeline give a decision something to stand on.

## What CPU Monitor shows
{: #what-cpu-monitor-shows}

CPU Monitor turns that chain into a few everyday views: live CPU temperature and frequency, RAM and battery state, multicore usage, status-bar and desktop overlays, CPU/RAM/battery widgets, an overheat alert and temperature and frequency history. It reads, converts, displays and warns; it does not change scheduling and does not claim to make the chip colder.

| Underlying layer | What CPU Monitor shows | What the user gains |
|---|---|---|
| Thermal and battery sensors | Live CPU and battery temperature | Separate heat sources |
| cpufreq policies | Live frequency and a per-core list | See throttling and core differences |
| ActivityManager memory info | RAM state | Tell whether stutter comes with low memory |
| Thresholds and time series | Overheat alerts and history curves | Intervene early and replay the trigger |
| Overlays and widgets | Status bar, desktop and home screen | No app switching during games or navigation |

Core monitoring is read-only and free; the deeper Powerful System Monitor toolset is part of Pro. People who spend time outdoors, play long sessions or use their phone while charging need less a pretty number than an early signal that it is time to pause. See the [CPU Monitor app page](/apps/cpu-monitor/) and the [CPU Temperature Monitor glossary entry](/glossary/what-is-a-cpu-temperature-monitor/).

## FAQ
{: #faq}

### Does CPU monitoring change processor frequency?

No. CPU monitoring reads the temperature, frequency, memory and battery data provided by the system and displays it. Frequency changes come from the Linux kernel's cpufreq scheduling and thermal management policies. A monitoring app that promises one-tap cooling or automatic overclocking has stepped outside the read-only boundary.

The Linux CPUFreq documentation defines `scaling_cur_freq` as a frequency reading under a policy, and Android's Thermal API provides thermal status and headroom; neither is a clock-control switch for apps. See the [Linux CPUFreq documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html) and the [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en).

### What is a normal CPU temperature?

There is no normal CPU temperature that applies across phone models. Start with the source — CPU thermal zone, battery or skin sensor — then look at the trend and what else is happening. Google's official guidance describes warm-up scenarios and self-protection behaviour; it does not set a single chip-temperature line for every Android device.

Google's Pixel safety guide lists 0–35°C as the best ambient operating range and warns about exposure above 45°C; that is ambient temperature, not internal SoC temperature ([Google Pixel safety and regulatory guidance](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)). Record your own device's baseline in everyday use, gaming and charging, then watch for a sustained climb, dropped frames or slower charging.

### Why does my phone heat up while gaming, watching video or navigating?

These tasks raise CPU and GPU, screen and radio power at the same time, and charging or hot surroundings add more heat. Google's help page explicitly lists video calls, camera recording, media playback, long navigation and resource-heavy apps while charging as common warm-up scenarios.

[Google's overheating help page](https://support.google.com/googleplay/answer/3333708?hl=en) also recommends avoiding direct sun and hot cars and lowering brightness. If heat appears only with one app, check that app's continuous foreground activity; if it also rises while charging, look at the power connection and brightness; if it is worse outdoors, get out of direct sunlight first.

### Why does a phone heat up in standby?

Standby heat often comes from background transfers, backup or restore, hotspot sharing or an abnormal app keeping resources busy. Sunlight, a hot room or continued charging can add to it. Google's help page lists data transfer, backup and network sharing among activities that make a phone warm.

Check whether the phone is plugged in or sitting somewhere hot, then look at battery use and network activity, and finally check whether CPU frequency stays above idle levels ([Google's overheating help page](https://support.google.com/googleplay/answer/3333708?hl=en)). A dark screen does not mean the device is idle.

### Does a hot phone shell mean the CPU is hot?

Not necessarily. What you feel is surface temperature, which may come from the battery, display, wireless charging or the surrounding air; a CPU thermal zone measures a different heat source. Mixing skin temperature, battery temperature and thermal-zone temperature into one number is a common source of misdiagnosis.

Android's Thermal API relates thermal headroom to slow-changing sensors such as skin temperature, BatteryManager exposes battery temperature as an extra, and Linux thermal documentation defines the `temp` attribute; see the [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) and [Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html).

### Why do different monitoring apps show different CPU temperatures?

Different readings usually mean a different object, unit or sampling rhythm, not that one app is simply wrong. One app may show a CPU thermal zone while another shows the battery or skin sensor; millidegrees, tenths of a degree and displayed Celsius can also be mixed up.

Linux thermal documentation defines `temp` in millidegrees, BatteryManager's `EXTRA_TEMPERATURE` is an integer battery reading, and PowerManager documents that thermal headroom tracks slow-changing sensors and may return `NaN` when called too often ([Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager), [PowerManager](https://developer.android.com/reference/android/os/PowerManager)). Check the source label and unit first, then the sampling interval.

### Does a high temperature always mean stutter or throttling?

No. Whether performance is limited depends on thermal status, headroom and vendor policy, not on one temperature number. Android uses 1.0 as the severe-throttling boundary, and readings can go above 1.0, so performance cannot be inferred directly from temperature.

[AOSP thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation?hl=en) distinguishes policies for `LIGHT`, `MODERATE` and `SEVERE` states, and Google's help page notes that a device may reduce CPU performance or charging speed, or switch off features ([Google's overheating help page](https://support.google.com/googleplay/answer/3333708?hl=en)). A high temperature with a steady frame rate means headroom remains; stutter at a modest temperature may come from RAM, background load or battery limits.

### Can one-tap cooling or clearing background apps really lower temperature?

A monitoring app cannot make a device colder by command; it can show readings and warn you. Cooling means stopping heavy work, unplugging, lowering brightness and moving out of direct sun or hot surroundings. The system's thermal manager enforces the actual limits.

[Google's help page](https://support.google.com/googleplay/answer/3333708?hl=en) recommends stopping resource-heavy features, avoiding hot environments and lowering brightness, and unplugging and pausing use until the phone cools if it overheats. If temperature falls after clearing background apps, the load went down; the cleaning action itself did not provide cooling.

### Does CPU monitoring use battery? Why is an overlay more noticeable?

Yes, but the cost comes mainly from screen drawing and sampling frequency rather than from reading an API. An overlay keeps drawing and refreshing numbers, so more updates mean more wakeups and more draw work.

Android uses app standby buckets to restrict background work and alarm frequency, and `TYPE_APPLICATION_OVERLAY` needs explicit user consent before an app can draw over other apps ([Android app standby buckets](https://developer.android.com/topic/performance/appstandby), [TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)). Refresh while visible, slow down when hidden and keep only a few key fields.

### Does CPU monitoring need root?

CPU monitoring based on public APIs does not need root. Android provides the Thermal API, BatteryManager and `ActivityManager.MemoryInfo`, so an app can read thermal state, battery and memory without modifying the system. Direct reads from nodes such as `/sys/class/thermal/` usually require higher privileges.

Android provides the [Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) and [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo). Judge a tool by how clearly it states its data sources, not by hints that it must bypass system limits.

### Why are phone CPU temperature and battery temperature different numbers?

They come from different sensors and describe different objects. Phone CPU temperature usually comes from a thermal zone near the SoC and reflects heat around the processor; battery temperature comes from the battery interface and matters for charging efficiency and long-term ageing. During gaming, the CPU zone may rise first; while charging and using the phone, battery temperature may deserve more attention.

[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) supplies the battery temperature extra and [Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html) defines thermal-zone temperature attributes; the two are not interchangeable. A single number cannot explain a phone that feels hot while the CPU reading stays modest.

### How should I set a CPU overheat alert threshold?

Set the threshold for a specific sensor rather than applying one universal number to every device. A battery-temperature alert should read the battery interface and a CPU-zone alert should read the matching thermal zone. Watch a few days of normal use, then place the reminder clearly above the everyday peak but early enough to act, with hysteresis or a duration check to prevent flicker.

Android's Thermal API describes throttling through thermal status and headroom rather than a fixed Celsius threshold, and Google's help page keeps the response focused on load, charging and environment ([Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [Google's overheating help page](https://support.google.com/googleplay/answer/3333708?hl=en)). An alert should lead to an action: pause the game, unplug the charger or move out of the sun.

### Why does multicore CPU monitoring need per-core data?

Phones often use big and little cores, and the system distributes work across cores with different capabilities. An average can hide one saturated core next to idle ones and can erase which cluster was throttled. Per-core or per-cluster frequency and usage show where the work actually went.

Linux CPUFreq manages frequency by policy, and one policy can cover several CPUs ([Linux CPUFreq documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html)). An average shows the outcome; per-core or per-cluster data shows task migration and the throttling process behind it.

## Glossary
{: #glossary}

| Term | Short definition |
|---|---|
| Thermal zone | A kernel-abstraction for a temperature-monitoring area, with type and temperature attributes |
| Skin temperature | Temperature near the phone's surface, often estimated from slow-changing sensors |
| Thermal headroom | A normalized measure of distance from severe throttling, from 0.0 to 1.0, with readings able to exceed 1.0 |
| Thermal status | An enumerated system state describing current throttling, from `NONE` to `SHUTDOWN` |
| Thermal throttling | A system action that limits performance to control heat |
| cpufreq | The Linux kernel subsystem that adjusts CPU frequency |
| Multicore monitoring | Watching per-core or per-cluster frequency and usage separately |
| Read-only monitoring | Reading and displaying data without changing scheduling or charging policy |

## References
{: #references}

The links below are official sources for the definitions and limits used above. Temperature claims are separated by source, unit and status so different sensors are never treated as one number.

- [Google Help: Keep your Pixel phone from getting too hot](https://support.google.com/googleplay/answer/3333708?hl=en)
- [Google Pixel safety and regulatory guidance: ambient temperature and heat exposure](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)
- [Android Thermal API: headroom, thermal status and sampling limits](https://developer.android.com/games/optimize/adpf/thermal?hl=en)
- [Android PowerManager: thermal status and headroom APIs](https://developer.android.com/reference/android/os/PowerManager)
- [AOSP thermal mitigation: status codes and intended use](https://source.android.com/docs/core/power/thermal-mitigation?hl=en)
- [Android NDK Thermal API reference](https://developer.android.com/ndk/reference/group/thermal)
- [Android BatteryManager: temperature extra and charging state](https://developer.android.com/reference/android/os/BatteryManager)
- [AOSP Health 2.1 HAL: battery temperature sysfs interface](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=en)
- [Linux power_supply sysfs ABI: temp in tenths of a degree Celsius](https://docs.kernel.org/ABI/testing/sysfs-class-power)
- [Android ActivityManager.MemoryInfo: available memory and low-memory threshold](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo)
- [Android: Manage app memory](https://developer.android.com/topic/performance/memory/manage-app-memory)
- [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android app standby buckets](https://developer.android.com/topic/performance/appstandby)
- [Linux Generic Thermal Sysfs driver documentation](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)
- [Linux CPUFreq performance scaling documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html)

## Further reading
{: #further-reading}

- [CPU Temperature Monitor glossary entry](/glossary/what-is-a-cpu-temperature-monitor/)
