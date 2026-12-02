# SEO 核心指标月度报告

> 本文件**独立维护**，专门记录每月核心 SEO 指标的趋势与详细分析。
> **更新方式**：每月初用 `../skills/seo-research/scripts/gsc_export.py` 拉取上月全量 GSC 数据（用法见 `SEO-PLAYBOOK.md` §7.1），然后：① 在下方趋势表加一行数字；② 在「每月详细分析」新增一个 `#### YYYY-MM` 小节说明变化原因与后续动作。**数据未拉到就留空并标注，不臆造数字。**
> **口径**：收录页数 / 点击 / 展现 / CTR / 排名来自 **GSC（Google 搜索）**；全站访问来自 **GoatCounter**（含所有来源，口径不同，仅作辅助参考）。导出的 CSV/JSON 统一落在 `seo/data/`（已 gitignore，凭据仍固定在 `skills/seo-research/scripts/gsc/`）；本文件只引用汇总数字，不直接引用被 gitignore 的导出明细。

## 核心指标趋势（跨月对比）

表内只放可横向对比的核心数字；每月变化原因见下方各月详细分析。

| 月份 | 收录页数 | GSC 点击 | GSC 展现 | CTR | 平均排名 | 全站访问 |
|---|---|---|---|---|---|---|
| 2026-10 | 见 GSC Indexing | 57 | 1789 | 3.19% | 10.3 | 515（整月） |
| 2026-11 | 463 页有展现 | 633 | 30797 | 2.06% | 11.6 | 2052（整月） |

> **口径**：2026-11 GSC 请求 11/1–11/30，API 实际返回 11/1–11/28（28 天，延迟约 2 天），GoatCounter 为 11/1–11/30 整月 **2052 次访问**；10 月为整月。因此**环比必须用日均**：GSC 点击 22.6/天 vs 10 月 1.8/天（约 12.5×）、展现 1100/天 vs 58/天（约 19.1×）；GoatCounter 68.4/天 vs 16.6/天（约 4.1×）。绝对值不可直接相减。
> **回填说明**：原先台账的 GSC 11/1–15（182 击 / 8280 现）与 GoatCounter 11/1–18（929 访问）为中间快照，已由完整月数据替代；原始导出在 `seo/data/nov2026full_*.csv`、`nov2026_*.csv`（被 gitignore）。
> **月内两段**：GSC 11/1–15 为 182 击 / 8280 现 / CTR 2.20% / 均位 15.5；11/16–28 为 451 击 / 22517 现 / CTR 2.00% / 均位 10.1。曝光放大 2.7 倍、排名前移 5.4 位，CTR 仅微降 0.2pp——CTR 下滑主要来自大量新页进入 20–60 位，不是整体点击崩塌。

## GEO 体检基线（AI 搜索准备度）

> 与上表 GSC/GoatCounter 是**不同口径**：这里测「页面适配 AI 搜索的先天条件」，不是流量。规则版本 geo-29-v2.0，方法见 `SEO-PLAYBOOK.md` §4.5，原始数据在 `data/geo/20261122/` 与 `data/geo/20261130/`（被 gitignore）。**规则版本不同时只做逐项对比，不比总分。**

### 首页基线（2026-11-22，历史留档）

首次体检只测首页 1 页，总分口径仅适用于这一页；保留作为纵向对比锚点，不与全站指标横向比较。

| 体检日 | 范围 | 总分 | 等级 | 覆盖 | 内容可抽取性 | 7 维得分（结构/语义/权威/结构化/覆盖/技术/AI适配） | 整改任务 |
|---|---|---|---|---|---|---|---|
| 2026-11-22（首页） | 1 页 | 55.45/100 | C | 29/29 | 18.5/100 | 16.8 / 9.6 / 4.0 / 4.85 / 4.7 / 4.5 / 11.0 | `SEO-PROGRESS.md` §2.G |
| 2026-11-30（首页复检） | 1 页 | 64.35/100 | C | 29/29 | 22.2/100 | 16.8 / 12.4 / 6.0 / 4.85 / 8.8 / 4.5 / 11.0 | `SEO-PROGRESS.md` §2.G（G20–G29） |

**11-30 复检结论**：同规则版本（geo-29-v2.0）总分 +8.90，但仍为 C；权威可信 6/16、可引用性 22.2/100（15 块全 F、理想长度 0 块）是主要短板；FAQPage schema 已覆盖但可见 FAQ 标题识别 0/75、Schema 缺 Organization。整改任务见 `SEO-PROGRESS.md` §2.G，原始数据 `data/geo/20261130/`。

**11-22 基线最弱三维**：权威可信 4/16（25%）、覆盖与用户价值 4.7/12（39%）、结构化 4.85/12（40%）——对应「缺数据支撑/缺主体信息」「缺多角度与 FAQ」「JSON-LD 相对 URL 报错」；这三项在 11-30 复检中分别升到 6.0 / 8.8 / 4.85，前两项有改善、结构化未变。
**已达标的底线**：抓取层无 AI 爬虫阻断，10 条 AI 平台链路全可达，sitemap/noindex/canonical 正常（这些不用改）。
**运营版一句话结论**：AI 能找到你，但客户真正会问的问题官网基本没答，所以转述不出有用的话。

### 全站基线（2026-11-22，首次全站体检）

> 覆盖 sitemap 全部 **675 页**（674 成功，1 页超时：`/th/apps/meow-mood-diary/`）。**不给单一总分**：675 页的差异不是一个数字能代表的；改用「分类型可引用性 + FAQ 覆盖率 + H1 健康度」作为全站口径。

| 页面类型 | 页数 | 均正文字数 | 可引用性均值 | FAQ 覆盖 | 判断 |
|---|---|---|---|---|---|
| 首页 home | 5 | 1300 | 19.8 | 0/5 | 🔴 全站最低，AI 入口短板 |
| 发布说明 release_note | 55 | 1606 | 21.9 | 0/55 | 🔴 偏薄 |
| 术语表词条 glossary_term | 135 | 1014 | 23.4 | 0/135 | 🟠 短小 |
| 文档 docs | 5 | 449 | 22.6 | 0/5 | 🟠 极薄 |
| 结构页 structure | 30 | 4525 | 26.8 | 0/30 | 正常 |
| 应用页 app | 54 | 3252 | 29.2 | 54/54 | 🟢 唯一全带 FAQ 的类型 |
| 博客中心 blog_hub | 35 | 4943 | 29.7 | — | 正常 |
| 术语中心 glossary_hub | 5 | 903 | 29.1 | — | 短小，低优先 |
| 文章 article | 350 | 8116 | 30.7 | 本地已有 schema，线上 0 | 🟢 内容最厚；B3 未部署 |

**全站汇总指标**：

| 指标 | 结果 | 说明 |
|---|---|---|
| H1 健康度 | 674 个成功评估页 H1 数量 = 1、异常 0；1 页超时无法评估 | 全站达标，不列入整改 |
| FAQ 覆盖率 | 仅应用页 54/54 有；其余类型线上 0 | 最高优先级缺口 |
| 可引用性分层 | 首页 19.8 最低 vs 文章 30.7 最高 | 首页是 AI 最常抓取的入口页 |
| 语言差距 | 中文文章均 3642 字 vs 英文 9077（约 40%）；中文应用页 1591 vs 英文 4200（约 38%） | 中文内容曾是 G04/G06 的真实瓶颈；两项已于 2026-11-24 完成，当前基线待 GSC 复测 |

**数据口径边界（必须连同数字一起看）**：

- 泰文（th）字数与 citability 全部作废：脚本 `count_chars` 不认泰文（实测一篇泰文真实 7836 字符被记作 388），只保留「页面存在且 200」这个事实。
- citability 绝对分不作质量判定：中文正则对英文/东南亚语言系统性低估，只用于**同语言内相对排序**（找哪页更弱）。
- 线上/本地差异：本次测的是线上站点，工作区本地改动（如 B3 的文章 FAQ schema）未部署，不计入本次结果。

**运营版一句话结论（全站）**：AI 能找到全站，但除应用页外，客户真正会问的问题官网基本没答，中文页还比英文薄约 60%。

**2026-11-30 全站复检**：680 页逐页抓取 680/680 成功、工程门禁 88/88 PASS；FAQPage schema 覆盖 app 55/55、article 350/350、glossary_term 135/135、release_note 55/55、home 5/5，但可见 FAQ 标题识别仍为 0/75；Glossary hub 可引用性 29.1→21.0；中文补厚后文章 中/英 比值 0.52、应用页 0.43（上期 0.40/0.38）。以上均属准备度，不代表已被 AI 引用。原始数据 `data/geo/20261130/`。

整改任务见 `SEO-PROGRESS.md` §2.G（11-30 复检后重排为 G20–G29）。

## 每月详细分析

#### 2026-10（基线月）

- **Google 搜索（GSC）**：展现 1789 / 点击 57 / CTR 3.19% / 平均排名 10.3。
- **真实搜索词**：`meow money`(3击/23现)、`meow manager`(2)、`meow money manager`(2)、`phone cpu temperature check`(1)、`android cpu temperature`(0/5)、`alternative ccleaner android`(0/1)、`aesthetic clock app`(0/1)。品牌词（meow*）已起量；长尾硬件词（cpu temperature / android）有展现无点击，是后续内容优化重点。
- **Top 页面**：`meow-money-manager`(21击/191现)、`pillar-flip-clock-apps-android`(6/77)、`pillar-cpu-temperature-monitor`(5/257)、`alternatives-to-widgetsmith`(3/123)。
- **国家（GSC）**：菲律宾 13 / 印尼 6 / 美国 5 / 马来 4 / 泰国 4 —— 英语区与东南亚并重。
- **设备**：Mobile 45 / Desktop 11 / Tablet 1（移动为主）。
- **GoatCounter 全站 515 访问**：来源 Google 50% / Email 13% / chatgpt 2% / bing 1% / DDG 1%；位置 US 26%·ID 7%·MY 6%·PH 5%·CN 4%·IN 4%；系统 Android 56%·iOS 12%·macOS 20%；手机 64%。
- **解读**：10 月为内容集群首月 + 中英双语优化落库，流量基数小属正常。CPU/Flip 集群已起量，移动端 + 东南亚特征明显；AI 引荐（chatgpt 2%）初现。后续重点：把「有展现无点击」的长尾硬件词补成深度内容，并用 Release Note 抬升新鲜度。（2026-11-20 注：A5 Release Notes 中心页已勾选归档至 `SEO_DONE.md`；Release Note 55 页近乎零流量的现状待 12 月 GSC 复测后回填数据。）

---

#### 2026-11（完整月：5 语全量 + 新内容集群后的首个完整观测窗）

- **Google 搜索（GSC，11/1–11/28；请求 11/1–11/30，API 延迟约 2 天）**：展现 30797 / 点击 633 / CTR 2.06% / 平均排名 11.6，463 页有展现。环比 10 月整月：日均点击 22.6 vs 1.8（约 12.5×）、日均展现 1100 vs 58（约 19.1×），但 CTR 3.19%→2.06%（−1.13pp）、平均排名 10.3→11.6（退 1.3 位）。月内两段：11/1–15 为 182/8280/2.20%/15.5，11/16–28 为 451/22517/2.00%/10.1——约 71% 的点击来自下半月，排名前移 5.4 位。
- **真实搜索词**：品牌词仍是最高点击来源——`meow money`(13击/119现/CTR 10.9%)、`meow manager`(12/118/10.2%)、`only clock`(7/65/10.8%)、`one widget`(5/52/9.6%)、`meow money manager`(4/57/7.0%)；高曝光零/低点击集中在泛品类词：`budget management`(0/1013/pos 56.4)、`floating window`(5/882/0.57%)、`assistive touch`(0/607)、泰文 `วันยูไอ`(1/558/0.18%)、印尼语 `jendela mengambang`(2/344/0.58%)、`nthing ui`(3/336/0.89%)、`crosshair`(4/277/1.44%)、`nothing ui`(0/202)。这些不是「没被看见」，而是词与页面意图错配或排名太靠后。
- **Top 页面**：`pillar-flip-clock-apps-android`(78击/1545现/CTR 5.05%)、`apps/meow-money-manager`(67/1087/6.16%)、`pillar-android-home-screen-widgets`(50/1005/4.98%)、`tutorial-meow-money`(29/418/6.94%)、`pillar-cpu-temperature-monitor-apps-android`(28/1376/2.03%)、`pillar-crosshair-apps-fps-android`(28/815/3.44%)、`alternatives-to-widgetsmith`(24/1161/2.07%)、`apps/one-widget`(23/431/5.34%)、`pillar-floating-assistant-apps-android`(23/454/5.07%)。较 11/1–15 的增量集中在 Flip Clock +66、Home Screen Widgets +38、Money Manager +37。
- **高曝光低 CTR 页（GSC 页面级，≥300 现）**：`glossary/what-is-budget-management`(1/1106/0.09%)、`id/glossary/what-is-assistive-touch`(0/897)、`glossary/what-is-a-floating-window`(9/1687/0.53%)、`glossary/what-is-galaxy-one-ui`(0/623)、`th/glossary/what-is-galaxy-one-ui`(1/686/0.15%)、`id/glossary/what-is-a-floating-window`(3/855/0.35%)、`glossary/what-is-a-crosshair`(4/943/0.42%)、`glossary/what-is-nothing-ui`(5/713/0.70%)；文章侧 `alternatives-to-cpu-z`(8/647/1.24%)、`alternatives-to-assistive-touch`(10/626/1.60%)、`pillar-budget-expense-tracker`(4/457/0.88%)、`pillar-cpu-temperature`(28/1376/2.03%)、`alternatives-to-widgetsmith`(24/1161/2.07%)。
- **11-21 改版后的局部验证**：按 `date × page` 拆分，`what-is-nothing-ui` CTR 0.34%→0.95%、`what-is-a-crosshair` 0.19%→0.70%、`id/glossary/what-is-a-floating-window` 0.26%→0.43%，说明 B2 的标题解决意图化在部分术语页有效；`what-is-budget-management` 仍 0/277（pos 52.3）、`what-is-a-floating-window` 微降 0.61%→0.46%，而 `pillar-cpu-temperature` 2.51%→1.08%、`alternatives-to-widgetsmith` 2.92%→1.31%。不能把全月低 CTR 一概归因于改版无效，也不能把 11-19 的支柱页重写视为已见效。
- **国家（GSC）**：美国 60击/5864现（CTR 1.02%、pos 16.1）、印尼 79/4651（1.70%）、印度 62/2351（2.64%）、泰国 47/2080（2.26%）、菲律宾 32/1519（2.11%）、马来 28/870（3.22%）、英国 27/1224（2.21%）。美国展现最大但 CTR 最低，是 title/description 优化的最大杠杆；东南亚与印度点击效率更高。
- **设备**：Mobile 476击/18945现（CTR 2.51%、pos 8.4）、Desktop 125/11019（1.13%、pos 17.1）、Tablet 32/833（3.84%）。移动优先策略与数据一致。
- **按语言页面聚合**：EN 529击/24043现（2.20%）、id 51/4157（1.23%）、th 33/1939（1.70%）、zh 20/1508（1.33%）、ms 7/385（1.82%）。非英语有曝光但 CTR 低，id 尤其明显。
- **GoatCounter 全站 2052 次访问（11/1–11/30；10 月 515，约 +298%）**：来源 未知 41%(841) / Google 31%(643) / chatgpt.com 2%(46) / Bing 合计 16 / Email 5；位置 US 15%(303) / ID 9%(193) / IN 9%(190) / TH 5%(102) / PH 4%(88) / MY 4%(82)；系统 Android 64%(1317) / Windows 15%(308) / macOS 9%(186) / iOS 8%(154) / Linux 4%(73)；屏幕 手机 69%(1404) / 电脑 20%(400) / 高 HD 电脑 6%(127) / 平板及小笔记本 5%(112)；浏览器 Chrome 90% / Safari 8% / Firefox 2%。
- **GoatCounter Top 页面**：首页 615(+176%)、`apps/meow-money-manager` 93(+111%)、`pillar-flip-clock` 87(+867%)、`pillar-android-home-screen-widgets` 66(+3200%)、`/meow` 58(+45%)、`alternatives-to-widgetsmith` 48(+700%)、`tutorial-meow-money` 42(+367%)、`pillar-cpu-temperature` 41(+215%)、`pillar-floating-assistant` 37(+1750%)、`/zh` 34(+1033%)；新增访问还包括 `/id` 27、`/th` 19、`/search` 21、`/docs` 13、`/faq` 2。
- **解读与方向**：内容扩张把日均曝光放大约 19 倍、日均点击放大约 12.5 倍，下半月排名明显前移；但 CTR 从 3.19% 降到 2.06%，原因是大量新页进入 20–60 位 + Glossary 抢到不相关 Head 词，而非旧页崩塌。下一步：① 优先改美国市场与高曝光低 CTR 页的 title/description（按 query 级证据写意图，不堆词）；② Glossary 泛 Head 词（budget management / floating window / assistive touch / one ui）不再靠标题硬打，把点击交给 Pillar/App 页；③ 复制「竞品替代 + 平台限定 + 2026」与 Flip Clock / Widgets 的增长模式，继续移动优先（GSC mobile CTR 2.51% vs desktop 1.13%；GoatCounter 手机 69%）；④ 非英语优先 id（1.23%）与 zh（1.33%），核对 hreflang 与本地化标题；⑤ chatgpt.com 引荐 46 次（10 月 2%、约 10 次），继续用 FAQ/schema 承接 AI 引荐；⑥ T-33 GSC「请求编入索引」受登录态限制未执行，URL 清单见 `SEO-PROGRESS.md` §2 待办。
- **落地记录（2026-11-30）**：U2 已上线——5 页 × 5 语 title/description 改写完成，25 个文件 title ≤60、description ≤160，URL/H2/正文未动；12 月同口径 GSC 复测这 5 页 CTR 与点击后回填本节。
- **落地记录（2026-11-30）**：G23 已上线——55 应用页从四角度扩为六角度（新增「是什么 / 为什么」），只用产品已有事实；12 月用 GSC 应用页点击与排名验收，不承诺即时 CTR 变化。
- **落地记录（2026-11-30）**：U3 已上线——8 个高曝光低 CTR 术语页（合计 6203 展现 / 22 点击）只改 description，写入查询词、平台与解决型示例；不动已验证的 title。12 月同口径 GSC 验收 CTR 与点击。
- **落地记录（2026-11-30）**：U4 已上线——3 个剩余高曝光低 CTR EN 文章家族（合计 1422 展现 / 17 点击）按同一 SERP 文案杠杆改写 5 语 title/description；id/zh 原目标已无 ≥300 展现的未处理页。12 月同口径 GSC 验收 CTR 与点击。
- **落地记录（2026-11-30）**：G20 已上线——全站 FAQ 可见问句改为 h3（产物 2130 个 / 605 页，0 个遗留 p 标签），可见标题与 FAQPage schema 逐字一致；作为 U5 的前置，12 月用 chatgpt.com 引荐数（基线 46）验收。
- **落地记录（2026-12-01）**：U1 已完成——用户手动向 GSC 提交 11 月批次 15 个 URL（`/faq/`、`/docs/`、`pillar-money-tracker` 各 5 语）；收录状态待 12 月同口径复测回填，明细见 `SEO_DONE.md` U1。
- **落地记录（2026-12-01）**：G28 已上线——首页保持原顺序，只增加 `#compare`/`#what`/`#faq` 三语义模块包装，复用现有文案、不新增内容；五语 `home_intro_end` 保持原文。产物验证 EN/ZH/Meow 均识别 3 模块；完整构建 + 88/88 PASS + htmlproofer 0 failure。C6.3 外部报告复测待跑，D21 视觉回归因环境无 `npm` 未运行。
- **落地记录（2026-12-02）**：T-48 已上线——`/apps/meow-todo-list/` title/description 按 11 月 GSC `schedule meow`（72 展现 / 0 点击 / 排名 4.1）改写为 schedule planner + to-do list 意图；URL/H2/正文未动。产物 meta 抽检通过，完整构建 705 页、site_audit 88 PASS / 0 FAIL / 0 WARN、htmlproofer 0 failure、perf_budget 6 PASS。12 月同口径 GSC 复测该词 CTR 与点击后回填本节。
- **落地记录（2026-12-02）**：T-49 已上线——按 11 月 GSC `subtask` 词族 227 展现 / 0 点击 / 均位 55.8、`/glossary/what-is-a-subtask/` 258 展现 / 0 点击，新增 EN/zh/id/ms/th 五语同骨架深度指南，覆盖定义、场景例子、拆解步骤、使用边界、常见误区与 Meow Todo List 用法。按用户反馈删除多语言词义对照节及翻译类 FAQ，词库同步移除 `subtask meaning`；11 H2、8 FAQ H3、11 锚点、6 表五语一致。封面及响应式变体已到位，五语 `check_article.py` FAIL=0/WARN=0；完整构建 710 页、Pagefind 47765 词、hreflang 710 页无失败、sitemap 710 loc、htmlproofer 711 文件/4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS，产物 meta/canonical/hreflang 抽检通过。12 月同口径 GSC 复测 `subtask` 词族 CTR、点击与术语页承接变化后回填本节。
- **落地记录（2026-12-02）**：T-50 已上线——`/posts/pillar-habit-tracker-apps-android/` 五语 title/description/首屏按 11 月 GSC `best habit tracker app Android 2026` 词族改写；Pillar 家族 68 展现 / 2 点击 / 均位 18.7，EN 页 48 展现 / 1 点击 / pos 24.5，6 个 Best 变体 0 点击。EN title 改为 `Best Habit Tracker App for Android 2026: Streaks and Widgets`，ID/MS 超长标题同步收敛，首屏前置 Android、免费核心、连续天数、小部件、提醒、离线与 CSV；URL/H2/H3/正文结构不变。五语 `check_article.py` FAIL=0/WARN=0，完整构建 710 页、Pagefind 47774 词、hreflang 710 页无失败、htmlproofer 4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS，产物 meta 抽检通过。12 月同口径 GSC 复测 Best 词族 CTR、点击与排名后回填本节。
- **落地记录（2026-12-02）**：T-51 已上线——`/glossary/what-is-a-habit-streak/` 五语 title/description 按 11 月 GSC 33 展现 / 0 点击 / 均位 18.5、`habit streak` pos 5.3–7.5 零点击改写为 how it works / how to count / restart 意图；EN/ID/MS 描述缺空格同步修复，五语 description 150–160，正文结构不变。五语 `check_article.py` FAIL=0/WARN=0，完整构建 710 页、Pagefind 47774 词、hreflang 710 页无失败、htmlproofer 4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS，产物 meta 抽检通过。12 月同口径 GSC 复测 `habit streak` 词族 CTR 与术语页点击后回填本节。

---

### 新增月份模板（复制后改日期填充）

```markdown
#### YYYY-MM

- **Google 搜索（GSC）**：展现 / 点击 / CTR / 平均排名。
- **真实搜索词**：`词1`(x击/y现)、`词2`(...)……（原始导出见 `seo/data/`）
- **Top 页面**：`页面1`(x击/y现)、`页面2`(...)……
- **国家（GSC）**：国家1 / 国家2 / ……
- **设备**：Mobile / Desktop / Tablet。
- **GoatCounter 全站 N 访问**：来源 ……；位置 ……；系统 ……；手机 …%。
- **解读**：本月做了什么、指标环比变化原因、后续重点。
```
