---
date: 2026-12-01 09:00:00 +0800
title: "Floating Windows and Assistive Touch on Android"
description: "Android floating windows and assistive touch in Floating Assistant: overlay permissions, AccessibilityService actions, touch pass-through and privacy checks."
layout: guide
image: /assets/images/covers/floating-window-assistive-touch-principles.webp
app_icon: /assets/images/apps/floating-assistant/icon.webp
tags: [Floating Assistant, Assistive Touch, Android]
lang: en
last_modified_at: 2026-12-01
---

A floating window keeps a small piece of interface above other apps; assistive touch turns a tap on that ball into back, home, recents, lock-screen or screenshot actions. Android floating assistants put the two together, which is what makes one-handed floating balls, edge balls and custom shortcuts possible. Floating Assistant lists both "display over other apps" and accessibility in its setup notes: the first lets the ball float, the second lets it stand in for physical keys. Keep the display and the action separate when judging these apps, and the difference between a floating assistant and assistive touch is easy to explain.

## Floating windows and assistive touch handle different layers
{: #two-layers}

A **floating window** (or overlay window) is a small interface layer that stays on top of the current app; **assistive touch** is an interaction pattern in which an on-screen button triggers an action. One decides where content is drawn, the other decides what happens when you tap. Terms such as Android floating assistant, floating ball and floating button describe what you see on screen; the capability boundary lives in the underlying APIs: the overlay is created with WindowManager, and global actions are performed by an accessibility service. That is why Floating Assistant requires two permissions.

People searching for a floating assistant or Android floating assistant usually want a button that stays on screen; searches for assistive touch, one-handed helper or edge floating ball already describe a use case. Best floating assistant Android, best assistive touch Android and best floating ball are product comparisons; floating assistant vs assistive touch, assistive touch alternative, customizable floating ball Android and one-handed floating ball care more about whether the buttons can be arranged to suit the user. Definitions are in the [floating window glossary entry](/glossary/what-is-a-floating-window/) and the [assistive touch glossary entry](/glossary/what-is-assistive-touch/).

A ball being visible does not mean it automatically has system-key abilities. This table lists the capability each element actually borrows, and the permission discussion below keeps returning to it.

| What the user sees | Layer | Platform capability | What it does not automatically provide |
|---|---|---|---|
| Floating ball, floating button, edge floating ball | Display layer | WindowManager overlay window | Global back and home actions |
| Back, home, recents, lock screen | Action layer | Accessibility service and matching action APIs | A persistently visible button interface |
| Floating clock, countdown | Display layer | Overlay window plus time calculation | Device readings or key replacement |
| CPU, RAM and battery readings | Display layer plus data source | Overlay window plus system state APIs | Cooling, cleanup or performance gains |

## What people are actually searching for
{: #search-intent}

Shorter queries tend to name a category; longer queries describe a specific need. Floating assistant, Android floating assistant, floating ball, assistive touch, floating button, one-handed helper and edge floating ball all describe the ball on screen. Best floating assistant Android, best assistive touch Android and best floating ball start comparing which one feels natural to use. Floating assistant vs assistive touch, one-handed floating ball, assistive touch alternative and customizable floating ball Android narrow the question to actions and customization.

Further down, search terms read almost like a requirements list: best floating assistant app Android judges overall experience, best assistive touch app Android 2026 looks for a yearly pick, one-handed floating ball Android and Android assistive touch alternative look for a replacement for physical keys, custom floating ball shortcuts ask how the menu can be arranged, edge floating ball gestures care about where the gesture lands, and floating assistant back home recents keys only care about the action set. Competitor terms such as Xiaomi floating ball alternative, iPhone assistive touch alternative, white dot alternative, Button Master alternative, SoftCircle floating assistant alternative, Baikaishui floating assistant alternative, Fooview floating ball alternative and Dragon Ball floating window alternative all return to the same two questions: can buttons be remapped, and are permissions explained clearly?

## What happens in the background when you tap the ball
{: #tap-path}

The moment a finger touches the ball, the overlay works out where the touch landed, the app translates that region into a specific action, and the system carries it out. Floating Assistant's ball can stand in for the back key because of that translation, not because the image itself has key abilities. Dragging the ball only changes window coordinates and has nothing to do with back or home. The distinction is useful when reading permissions: one layer makes the button visible, the other makes it work.

| Stage | What happens | Boundary |
|---|---|---|
| Overlay receives the event | The window receives touches inside its own bounds and works out whether they landed on the ball centre, a menu item or the drag area | Taps outside its bounds should pass to the window below |
| App maps the input | A region is mapped to back, home, volume, screenshot or a quick launch | The mapping table is defined by the app; the system does not decide for it |
| Action layer executes | Global actions go through the accessibility service; some in-app actions use the matching interface | What the service can do depends on its declaration and user consent |
| System returns the result | The interface goes back one screen, switches home, opens recents or completes a screenshot | Results depend on system state; the app cannot guarantee identical behaviour in every scenario |

The accessibility uses listed in the Floating Assistant description — lock screen, home, recents, back, screenshot, and turning on the torch with the camera without taking a photo — all belong to that second half. The ball itself only gives the user a stable place to tap. A request such as floating assistant back home recents keys is no longer just "draw a button" once you reach this part of the chain.

## How a floating window draws above other apps
{: #overlay-drawing}

When a normal Android app wants to layer its interface over other windows, the common choice is `TYPE_APPLICATION_OVERLAY` from WindowManager. Google describes it as an overlay window above all Activity windows but below critical system windows such as the status bar and the input method, and states that it requires the `SYSTEM_ALERT_WINDOW` permission. That window type is why a floating ball can float above a game or navigation app; it has nothing to do with screenshots or global top-most tricks. See [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) and [Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW).

The "Display over other apps" toggle in system settings is the user-facing name of that permission. Since Android 11, `ACTION_MANAGE_OVERLAY_PERMISSION` sends the user to the top-level settings page; the package name in the intent no longer targets a specific app, and the user has to pick one. Google says this makes consent more deliberate. Overlay permission is not granted automatically at install time, so check the switch in system settings. See [Android 11 permission updates](https://developer.android.com/about/versions/11/privacy/permissions).

The same WindowManager documentation also lists `TYPE_ACCESSIBILITY_OVERLAY`, for connected accessibility services that highlight focus or offer quick interactions; the `AccessibilityService` reference also notes that accessibility services can draw overlays. You cannot tell which route a ball takes from its appearance alone. Floating Assistant asks for both "display over other apps" and accessibility, and its permission screens are the place to check.

Google also states that the system can adjust an overlay window's position, size or visibility at any time to reduce visual clutter and manage resources. A ball moving to another side, or briefly disappearing when a full-screen video or the keyboard appears, can come from that rule. Edge floating ball gestures decide which side the ball snaps to and what a gesture triggers, but the system keeps the final say; do not treat a changed position as a lost setting.

## How assistive touch performs back, home and recents
{: #assistive-actions}

Assistive touch can perform actions because of `AccessibilityService`. Google describes it as a component started by the system after the user explicitly enables it, receiving accessibility events in the background and allowed to act on the user's behalf; global actions such as back, home, the notification shade and recents go through `performGlobalAction()`. That is the route behind requests such as floating assistant back home recents keys. See [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService) and [Create an accessibility service](https://developer.android.com/guide/topics/ui/accessibility/service).

| Action type | Official interface | Common floating ball mapping |
|---|---|---|
| System-level navigation | `performGlobalAction()`, for example `GLOBAL_ACTION_BACK`, `GLOBAL_ACTION_HOME` and `GLOBAL_ACTION_RECENTS` | Back, home, recents |
| In-app element actions | `AccessibilityNodeInfo.performAction()` | Targeted taps, scrolling and similar actions |
| Gesture dispatch | `dispatchGesture()` when configured | Custom interactions such as swipes and long presses |

Google's Views guide separates the two kinds of operation: tapping or scrolling a specific element needs the event source and node information, while actions that affect the whole system call `performGlobalAction()`. Reading window content also requires the service to set `canRetrieveWindowContent`; enabling accessibility does not automatically grant screen reading. See [Build your own accessibility service](https://developer.android.com/guide/topics/ui/accessibility/views/service).

An accessibility service is enabled by the user in settings and stops when switched off. It is not the same thing as overlay permission: one decides whether a service may act on the user's behalf, the other decides whether a window may appear above other apps. When choosing an assistive touch alternative, an action list that matches its stated purpose and can be turned off at any time matters more than the colour of the ball.

## Why the two permissions cannot replace each other
{: #permission-boundary}

Overlay permission controls where a window is drawn and accessibility permission controls which actions can be performed; their definitions were different from the start. `SYSTEM_ALERT_WINDOW` lets an app create an overlay window and Google documents it together with `TYPE_APPLICATION_OVERLAY`; `AccessibilityService` must be enabled by the user in settings and handles event callbacks and acting on the user's behalf. Granting drawing permission does not confer back and home ability; enabling accessibility does not automatically provide the "display over other apps" grant a normal app needs to overlay. Floating Assistant lists both for exactly that reason.

| Permission state | What it can do | What is still missing |
|---|---|---|
| Drawing permission only | Draw a ball, clock or readings above other apps | No guarantee of global back, home or multitasking actions |
| Accessibility permission only | The service can declare and perform permitted actions and can use the accessibility overlay interface | A normal app overlay still needs the matching window grant |
| Both granted | The button is visible and the action layer can be called | Purpose notes, event scope and privacy statements still need review |

For restraint, stated purposes are more convincing than the number of permissions: a ball and readings explain the overlay; back, home and screenshot explain accessibility. If an action has no clear purpose, or the app treats reading window content as a default capability, it is worth a second look.

## The floating ball's touch boundary: buttons, dragging and pass-through
{: #touch-boundary}

A floating ball occupies only a small area, and the hard part is stopping it from swallowing taps across the whole screen. WindowManager provides several window flags for this: `FLAG_NOT_FOCUSABLE` keeps the window from taking key focus so key events continue to the window behind it; `FLAG_NOT_TOUCH_MODAL` lets pointer events outside the window reach the layer below; `FLAG_NOT_TOUCHABLE` stops the window itself from receiving touches at all. A tappable ball and a transparent readings layer use different combinations, and the wrong one will block a game or the keyboard. See [WindowManager.LayoutParams window flags](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

A tappable ball handles touches inside its own bounds and updates window coordinates when dragged; a transparent readings layer is better off handing touches through. Since Android 12, however, touches that pass through a `FLAG_NOT_TOUCHABLE` window must also meet the conditions Google lists: same UID, trusted window, window not visible or sufficiently transparent, and so on. `TYPE_APPLICATION_OVERLAY` is not a trusted window, and the documented maximum obscuring opacity is 0.8. A layer that looks transparent but covers a large area is not guaranteed to pass touches through just because it does not accept them.

Edge floating ball gestures and a floating button that does not block a game are two things to test separately. Which side the ball snaps to and how long press or double tap trigger are up to the app; whether it blocks a game depends on window flags and system security policy. Tap just outside the ball and see whether the game receives the click, then try long press, double tap and dragging to an edge; one-handed floating ball only feels natural when all of those work.

## Why a floating clock and system monitoring share the same layer
{: #clock-and-monitor}

Floating Assistant's floating clock, countdown and CPU/RAM/battery monitor all sit on the overlay, but their data comes from different places: time from the system clock, monitoring readings from battery, thermal and memory interfaces. Overlay permission only lets those numbers stay above a game or full-screen app; it does not produce readings, and accessibility permission does not measure temperature. When a monitoring number looks wrong, check its source and unit rather than the ball's position. The chain behind CPU readings is covered in [CPU monitoring principles explained](/posts/cpu-monitoring-principles/).

| Module | Display layer | Action or data source |
|---|---|---|
| Assistive touch ball | Overlay window | Accessibility global actions, app-defined shortcuts |
| Floating clock and countdown | Overlay window | System time and timer state |
| Floating monitor | Overlay window | CPU temperature, usage, RAM and battery readings |
| One-tap boost | Button on the overlay window | Memory cleanup action performed by the app |

Putting buttons, a clock and monitoring into one overlay saves the trouble of switching apps back and forth and costs screen space. For a long game where you want to see temperature, collapse the clock; for full-screen video, turn monitoring off. Modules can be dropped as needed, provided you know whether you are switching off a display, an action or a reading.

## Permissions and privacy: what to check before installing
{: #privacy-check}

A floating assistant has to stay above other apps, so its permission notes deserve a careful read. Whether the overlay only appears when needed, which actions and events the accessibility service declares, and whether the app states that it does not collect personal data matter more than a good-looking interface. Google's `AccessibilityService` documentation states that a service can request to query the contents of the active window; accessibility is therefore a fairly broad interface, and permission is best given to apps whose purpose is clearly explained. Floating Assistant states publicly that accessibility is used only for the listed controls and that it does not collect personal data; whether to accept still comes down to the permission list and privacy statement shown at install time.

Four things are worth checking:

- **Matched purpose.** Back and home need accessibility; the ball and readings need the overlay. If the purpose does not line up, look for an explanation.
- **Event scope.** Check whether the app declares that it reads window content and whether the description explains why.
- **Easy switching.** Being able to collapse the overlay and turn accessibility off in system settings is safer than leaving both on by default.
- **Obstruction scenarios.** When entering a password, confirming a payment or watching full-screen video, any overlay can get in the way; collapsing it briefly is more direct than adjusting opacity.

For an assistive touch alternative, a clear permission boundary matters more than the word "lightweight". Floating Assistant lists actions, clock, monitoring and permission purposes separately, so the checklist above can be worked through item by item.

## How Floating Assistant combines the two layers
{: #floating-assistant-mapping}

Floating Assistant brings assistive touch, a floating clock and a floating monitor into one movable overlay. The ball can carry back, home, recents, volume, lock screen, screenshot, torch and quick app launch; the clock and monitoring modules show time, CPU temperature, usage, RAM and battery in the same layer. In the layering described above, that means several small views attached to one display entry, with actions still going through accessibility and readings still coming from their own system interfaces. Setup also asks for "display over other apps" and accessibility before the menu and appearance can be adjusted.

| User action | What happens in the display layer | What happens in the action or data layer |
|---|---|---|
| Tap the back button | A button region on the ball receives the touch | The accessibility service triggers the back action |
| Drag the ball to an edge | Overlay window coordinates are updated | No system navigation is involved |
| Open the floating clock | A time view is added to the overlay window | System time is read and counted |
| View CPU readings | A monitor view is added to the overlay window | Temperature, usage and memory state are read |
| Tap one-tap boost | A button on the overlay window receives the touch | The app performs a cleanup action |

A few minutes on the basics is time well spent: decide which edge the ball snaps to and which buttons go in the menu, then whether to add the clock and monitoring. The setup order does not need repeating here; the in-app settings page already lays out the path.

## FAQ
{: #faq}

### Can overlay permission let an app read other apps' content?

The overlay permission itself only creates an overlay window, and Google documents it together with `TYPE_APPLICATION_OVERLAY`. Reading window content is a configurable capability of an accessibility service and also requires the user to enable the service in system settings. Check two things when judging an app: whether it declares that it reads window content, and whether its privacy statement matches what its buttons do. See [TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) and [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Why can a floating ball go home without pressing a physical key?

Because an accessibility service can call `performGlobalAction()` to perform system-level actions. Google's documentation lists constants such as `GLOBAL_ACTION_BACK`, `GLOBAL_ACTION_HOME` and `GLOBAL_ACTION_RECENTS` for back, home and recents. The floating ball provides the trigger; the system performs the action. See [Create an accessibility service](https://developer.android.com/guide/topics/ui/accessibility/service).

### Does assistive touch need root?

The public API route does not need root. `AccessibilityService` is enabled by the user in settings and acts on the user's behalf within the granted scope; normal app overlays also have their own permission and window type. Root only comes up when bypassing public APIs, not as a prerequisite for assistive touch. See [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Why does a floating ball block game taps?

Most often the overlay is accepting pointer events outside its own bounds, or a transparent layer has the wrong touch flags. `FLAG_NOT_TOUCH_MODAL` hands pointer events outside the window to the layer below, and `FLAG_NOT_FOCUSABLE` enables the same behaviour; `FLAG_NOT_TOUCHABLE` stops the window receiving touches altogether. Since Android 12 the conditions Google lists must also be met, and `TYPE_APPLICATION_OVERLAY` is not a trusted window. See [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

### Why does the system move or hide the floating ball?

Because the system keeps the authority to manage overlay windows. The official `TYPE_APPLICATION_OVERLAY` documentation says the system can change such a window's position, size or visibility at any time to reduce visual clutter and manage resources. Adjustments when a full-screen app, keyboard or system surface changes are not necessarily a forgotten setting; drag the ball back where you want it and check that permission is still on.

### What is the difference between a floating assistant and assistive touch?

Assistive touch is an interaction concept; a floating assistant is one class of Android implementation. The first emphasises replacing physical keys with on-screen buttons for back, home, volume or quick actions; the second usually bundles a floating ball, a floating clock and monitoring into one overlay. For the concept-to-implementation relationship, see the [assistive touch glossary entry](/glossary/what-is-assistive-touch/) and the [floating window glossary entry](/glossary/what-is-a-floating-window/).

### What is Floating Assistant's accessibility permission used for?

The feature description lists lock screen, home, recents, back, screenshot and turning on the torch with the camera without taking a photo, and states that no personal data is collected. All of those fall into the "act on the user's behalf" layer; whether to grant access still depends on the service description and privacy terms shown at install time.

### Do a floating clock and floating monitor use more battery?

More persistent views mean more drawing, and more frequent updates make the cost clearer; actual power use depends on what is displayed and how often it refreshes. Save power by enabling only the modules you need now, slowing updates when they are not visible, and not stacking a full screen of metrics into the overlay. See [CPU monitoring principles explained](/posts/cpu-monitoring-principles/) for the sources and limits of monitoring readings.

### Are Android floating balls and iPhone AssistiveTouch the same implementation?

No. They solve similar interaction problems but run on different systems, with different permission names and interfaces: Android uses overlay windows and accessibility services, while iOS provides AssistiveTouch in the system. The same concept does not mean the same implementation, and permission scope is easy to miss when choosing. For the concept comparison, see the [assistive touch glossary entry](/glossary/what-is-assistive-touch/).

### How can I tell whether an assistive touch alternative asks for too much permission?

Whether purposes can be matched item by item is the first check: a floating button needs the overlay, while global back and home need accessibility. Then check whether the service declares that it reads window content and whether the app explains why. Finally confirm that the overlay can be collapsed at any time and accessibility can be turned off in system settings. The longer the permission list, the more each item needs a purpose; "no root" and "lightweight" say nothing about boundaries.

## Glossary
{: #glossary}

| Term | Short definition |
|---|---|
| Floating window | An interface layer that stays above the current app, also called an overlay window |
| `TYPE_APPLICATION_OVERLAY` | The overlay window type commonly used by normal apps, above Activity windows and below the status bar and keyboard |
| `SYSTEM_ALERT_WINDOW` | The "display over other apps" permission used to create an overlay window |
| `AccessibilityService` | A service bound by the system after the user enables it, able to act on the user's behalf within the granted scope |
| `performGlobalAction()` | The interface for system-level actions such as back, home and recents |
| `FLAG_NOT_TOUCH_MODAL` | A window flag that hands pointer events outside the window to the layer below |
| Accessibility overlay | An overlay used by an accessibility service to highlight focus or offer quick interactions, not the same as a normal app overlay |
| One-handed floating ball | An interaction pattern that puts high-frequency actions within thumb reach |

## References
{: #references}

The links below are official sources for the permission and interface definitions used above. Window drawing, touch dispatch and accessibility actions each have their own documentation; do not mix the two permissions together.

- [Android WindowManager.LayoutParams: window types and flags](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android Manifest.permission: SYSTEM_ALERT_WINDOW](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW)
- [Android 11 permission updates: overlay permission settings entry](https://developer.android.com/about/versions/11/privacy/permissions)
- [Android AccessibilityService: lifecycle, window content and overlays](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService)
- [Android create an accessibility service: performGlobalAction and global actions](https://developer.android.com/guide/topics/ui/accessibility/service)
- [Android build your own accessibility service: node actions and window content configuration](https://developer.android.com/guide/topics/ui/accessibility/views/service)

## Further reading
{: #further-reading}

- [Floating window glossary entry](/glossary/what-is-a-floating-window/)
- [Assistive touch glossary entry](/glossary/what-is-assistive-touch/)
