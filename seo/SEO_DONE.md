# SEO 已落地记录（DONE）

> **用途**：归档所有已完成 / 已落地的 SEO 优化项、已并入硬门禁的措施与历月完成记录。**只供查阅，不用于排期**。
> **待做事项见**：`SEO-PROGRESS.md` §2（唯一排期依据）。
> **最后更新**：2026-11-30
> **语言范围**：5 语并行（EN 根 + `/zh/` `/id/` `/ms/` `/th/`）。所有已落地项默认全语言同步。
> 状态图例：✅ 已落地　♻️ 持续运营中　⏸️ 暂缓

---

## 1. 技术地基 / 一次性内容（2026-10 完成）

| 编号 | 任务 | 分类 | 状态 | 完成 |
|---|---|---|---|---|
| T-01～T-03 | sitemap / robots / GSC 验证提交 | 技术 | ✅ | 2026-10 |
| T-04～T-08 | app description / JSON-LD（SoftwareApplication、FAQPage、Breadcrumb、BlogPosting） | 技术/内容 | ✅ | 2026-10 |
| T-09～T-13 | alt 关键词化去重 / canonical / OG 图 / CWV 首屏懒加载 / 提交 feed | 技术 | ✅ | 2026-10 |
| T-14～T-17 | App Guides 回链 / tags 聚合 / 相关文章区块 | 内链 | ✅ | 2026-10 |
| T-18 | Glossary 词汇页（现 27 条/语言） | 内容/AI | ✅ | 2026-10 起持续 |
| T-19～T-20 | Pillar 新鲜度时间戳 / 404 + 站内搜索（Pagefind 5 语分片） | 内容/体验 | ✅ | 2026-10～11 |
| T-23～T-24 | Bing WMT / IndexNow 自动提交 | 技术/AI | ✅ | 2026-10 |
| T-34 | 既有文章人工审核与完善（10 组全量复核完毕） | 内容质量 | ✅ | 2026-11-05 |

## 2. 一次性优化项（2026-11 完成）

| 编号 | 优化项 | 分类 | 结论 | 完成 |
|---|---|---|---|---|
| T-22b | BlogPosting `dateModified` / author 细化 | 结构化 | 统一 include 输出 `datePublished` / `dateModified` / author，关闭 seo-tag 重复 BlogPosting | 2026-11-18 |
| T-29 | 图片再优化（AVIF / srcset / 预载） | 性能 | 构建生成 AVIF 缩略图，卡片/首图用 `picture`，首图 `link rel=preload` | 2026-11-18 |
| T-36 | `money tracker` 独立支柱页 | 内容 | 5 语同骨架上线，词库标 `已覆盖(pillar-money-tracker)` | 2026-11-18 |
| T-37 | 治理 Glossary 高曝光零点击词（约 1736 现/2 击） | 内容/CTR | 4 个高曝光术语 × 5 语补 `app_slug`，layout 加「解决方案」导流区；`one ui` 等无关 Head 词停扩 | 2026-11-18 |
| T-38 | 按 GSC 实测词重写低 CTR 支柱页 title/description | 内容/CTR | CPU 温度页强化 `cpu temperature monitor` / 2026 / CPU-Z alternative，小组件页强化 `best widget apps for android` / custom widgets / KWGT alternative；5 语同步 | 2026-11-18 |
| T-39 | 非英语 CTR 与 hreflang | i18n/CTR | id/th 4 个高曝光术语 × 2 语改本地词 + 解决意图标题；hreflang 全站复核成环 | 2026-11-18 |
| T-41 | AI 搜索与移动优先 | AI/体验 | Glossary 加 `DefinedTerm` JSON-LD；CTA 改移动友好卡片；新支柱页沿用移动优先内链 | 2026-11-18 |
| T-42 | Docs 区 55 篇 tutorial + `/docs/` 中心页 × 5 | 内容/内链 | layout 改 `docs`、加中心页与导航入口，URL 不变；详见 `CONTENT-HUB-PLAN.md` | 2026-11-18 |
| T-44 | 文章页宽屏三栏（≥1280px） | 内链/体验 | 左 sticky 目录、中正文、右 sticky 推荐；窄屏退回单栏；5 语同步 | 2026-11-19 |
| A2 | 重写低 CTR 高曝光支柱页 title/description | 内容/CTR | `pillar-cpu-temperature`（622 现/2.1%）与 `pillar-android-home-screen-widgets`（pos 29.5）5 语重写：高 intent 竞品词前置（CPU-Z / KWGT Alternative），标题 ≤60 字符、描述 150–160 且含主词；EN/ID/MS/TH 字符全部达标，无裸 `&`。**美国市场（1524 现/1.2%）为国家切片非独立页，其低 CTR 由这两个 EN 支柱页 + Glossary 治理（T-37）承接，未单独建页。** | 2026-11-19 |
| A3 | 非英语 CTR 专项 | i18n/CTR | **hreflang 复核**：全站 675 页 / 4050 条 alternates 静态校验，语言集 `{en,zh,id,ms,th,x-default}` 齐全、目标页全存在、成环 0 异常，无需修改。**本地化标题**：ms 27 个术语页从直译式 `Apakah X?` 改为「本地词 + 解决意图」（对齐 T-39 已验证的 id 模式，如 `Tetingkap Terapung Android: Cara Kerja dan Kebenaran`、`Pengurusan Bajet: Cara Atur Bajet Harian dan Bulanan`），全部 ≤60 字符；id/th 高曝光页 T-39 已处理，不重复。移动端优先由 ≤60 字符标题（移动端 SERP 不被截断）承接。 | 2026-11-19 |
| A4 | 标签 / 主题聚合页（主题中心） | 内容/内链 | `/tags/` 从平铺标签云改为**三层主题中心**：按 App 产品（11 标签）/ 品类主题 / 内容类型分组，每组带五语本地化标题；新增共享模板 `_includes/tag-index.html` + `tag-index-group.html`，五语 tags.md 统一引用（D18 骨架一致）。入口：主导航与 footer 按要求不放（**主导航/footer 未改**）；博客列表页新增右栏标签入口，复用文章页 `aside-tags-block` 样式（无卡片背景、Tags 标题），按 `Browse by app → Browse by topic → Browse by content type` 顺序完整列出三类标签；分组逻辑抽为共享 `_includes/tag-groups.html`，与 `/tags/` 主题中心同一白名单与顺序。与文章页同口径：`container--wide` 加宽、正文固定 992px、右栏 sticky，仅 ≥1580px 显示（窄屏隐藏不挤压正文）；页头已有 `tags_index_link` 指向 `/<lang>/tags/`。D11 内链闭环通过、41 个 tag 锚点零断裂；D21 多视口无溢出；`/tags/` 基线不变（groups 41/41/47/47/48、items 290/290/292/292/292）。UI 五语补 `topics_by_app/category/type` 三键。41 个 tag 锚点零断裂；五语 groups 41/41/47/47/48、items 290/290/292/292/292 全保留；审计 75 PASS、htmlproofer 通过。未新增独立 `/topics/` 集合（避免 5 份 config 与集合分离的 P0 风险）。 | 2026-11-19 |
| A5 | Release Notes 中心页 | 内容/内链 | 11 App × 5 语共 55 页 Release Note 已上线（D20）：每 App 一个结构化聚合页、每版本作为页内条目呈现，标题后缀五语本地化；`_layouts/app.html` 底部与 `_layouts/release-note.html` 回链构成 App ⇄ Release Note 双向环链。数据由 `skills/release-notes/scripts/update_release_notes.py` 从升级日志解析生成，D20 五项硬门禁（覆盖/frontmatter/正文/标题本地化/内链）全绿。 | 2026-11-20 |
| E3 | Release Notes → 更新中心 | 内容/内链 | 与 A5 合并执行，不重复立项；随 A5 一并归档。 | 2026-11-20 |
| B3 | 新增 FAQ 问答中心 | 内容/结构化数据 | 5 语新增 `/faq/` 中心页，集中全站问答索引：每语 338 条（App front matter `faq` 11 App/51 条 + 文章正文 `faq-q` 70 篇/287 条），按「按应用 / 按指南」分组列出问题并锚点跳转到来源页答案。**零手工步骤**：新增 `_plugins/faq_index.rb` 在每次构建时自动解析文章两种 FAQ 标记（`**Q**` 与教程的 `### Q`），注入稳定 `id="faq-N"` 锚点、`page.faq_items` 与 `site.data.faq_index`；编辑 FAQ 后只需正常构建，无需再跑脚本，也不再维护生成物 `_data/faq_posts.yml`（已删除）。答案与 `FAQPage` schema 留在各自来源页：App 页复用共享 `_includes/faq-jsonld.html`，文章页由 `guide-jsonld.html` 对自身可见 FAQ 输出 schema（每篇独立，利于 PAA）；中心页只做问题索引、不重复答案、不输出 schema，页面体积从首版 245–415KB 降至 65–86KB。插件同时修复了 id/ms 的 App 答案含 `&` 被 markdownify 转成 `&amp;` 污染 schema 的问题。五语 UI 补 `faq_hub_intro/faq_hub_stats/faq_by_app/faq_by_guide/faq_link` 五键；博客页眉（`/blog/` 等）三连入口后追加 FAQ 入口，**主导航/footer 未改**（沿用 A4 口径）。CSS 新增 `.faq-hub__*` 索引列表样式，字号/字重/边框/间距全部走 D22 令牌。SITE-AUDIT：D03 结构页 9/9→10/10、`STRUCT` 加 `faq`，顺手修正 §4 D03 陈旧口径（posts 69→70、pages 8→10）。完整构建 680 页；htmlproofer 681 文件 / 2988 内链 / 0 failure（含 338×5 个 `#faq-N` 锚点）；§5 静态脚本 82 PASS / 0 FAIL（D14 1 条为新增 `faq.md` 未跟踪告警，人工确认通过）；D21 四视口（375/768/1024/1920）中心页 `scrollWidth == clientWidth`，无横向溢出，338 链接全渲染。 | 2026-11-21 |
| B2 | Glossary 扩量与解决方案区（T-18x） | 内容/内链/CTR | 实测 27 术语 × 5 语共 135 页已全部落地，台账号「20/规划 27、补 7 页」为滞后口径，本轮不新建页而是完成「定义页 → 解决中心」升级：① 五语索引页补齐 5 个此前漏列的预算术语（zero-based / envelope / rollover / sinking fund / category budget），并按 5 类问题分组（预算与金钱 / 习惯心情效率 / 时钟小组件 / 设备工具性能 / 游戏与个性化），5 语各 27 条；② 27×5 术语页标题全部从定义式 `What Is X?` 改为解决意图式（如 EN `Budget Management: Set Category Limits and Track Spending`），EN/ID/MS/TH ≤60 字符；③ `app_slug` 从 4 术语扩到 23 术语 × 5 语（共 115 页），共享 layout「解决方案」区自动输出手册 + App CTA；4 个无对应产品的平台/UI 术语按 T-37 口径不扩；④ 描述补产品方案词并按 D06 ≤160 字符精简；⑤ App 详情页与 Pillar 文章的 Related terms 链接文本全量同步为新标题（5 语各 50 条），记账类补 5 个预算术语回链（5 语各 +10 条）；⑥ 新增 `_data/glossary_pillars.yml`（app→Pillar 单一来源映射）+ `<lang>` UI `related_guide` 键，Glossary layout 自动渲染「相关指南」区块，形成 Glossary ⇄ App ⇄ Pillar 闭环。D18/D21/D22 全绿；htmlproofer 1293 内链 0 failure。 | 2026-11-21 |
| GEO-01 | 首次 GEO 体检（甲戟 7 维 29 项） | AI 搜索/基线 | 首页体检完成：55.45/100（C），29/29 项全评估，20 项待整改合并为 14 个可执行任务。基线分进 `SEO-METRICS.md`、方法进 `SEO-PLAYBOOK.md` §4.5、任务进 `SEO-PROGRESS.md` §2.G，原始数据在 `data/geo/20261122/`（被 gitignore）。体检中发现并纠正三处通用话术误判：正文占比低≠SSR、Schema error 根因是 config 相对 URL、ICP 备案不适用本站。**体检已完成，整改任务仍待做（见 §2.G）**。 | 2026-11-22 |
| G18 | 中文文章/应用页正文补厚 | 内容/AI（7 维覆盖与用户价值） | `_posts/zh/` 70 篇 + `_apps_zh/` 11 页全部补厚：每篇在每个 H2 内补中文场景、取舍、可核对事实（不直译、不编造），应用页用 H3 组织「适合谁/怎么用/免费 vs Pro/限制」等多角度；中文正文净字符 269K→360K（+34%）。骨架严格对齐英文：H2/H3 序列、插图 URL 集合与章节锚点、TOC 项数全部对等；`{:.faq-q}` 标记 14 篇带空格写法统一为标准式。配套把 `site_audit.py` 骨架检查从「绝对行号对齐」改为「章节锚点 + 骨架块序列（忽略列表项）」，消除补厚与逐行对齐的冲突（同步见 `SITE-AUDIT.md` I18N-13/16/17/18）。完整构建 680 页 + htmlproofer 681 文件/2988 内链 0 failure + 审计 86 PASS/0 FAIL。 | 2026-11-24 |
| G04 | 二级标题首段改结论句（全站） | 内容/AI（C7.1/C7.2 可引用性） | 全 5 语 405 个文件（文章 + 应用页）的 3142 个正文性 H2 首段改为独立成立的结论句：产品/功能名开头 + 原文已有数字 + 边界，英文 90–160 词 / 中文 150–300 字 / id·ms·th 100–200，少代词；跳过目录、相关术语、小结、FAQ、延伸阅读等功能性标题与容器型 H2。英文样板 `_posts/2026-08-26-tutorial-only-clock.md`；表格型/列表型 H2（id 17 + ms 8 + th 1）另补 26 段结论句。硬红线：H2/H3 标题、图片、目录、表格、frontmatter 全部零改动，数字只用原文已有、不编造，内链原样保留。结构校验 404 文件 0 错误；修复 agent 误删的 id 关键词 `aplikasi catatan keuangan terbaik`。完整构建 680 页、Pagefind 5 语 43579 词、htmlproofer 681 文件/2988 内链 0 failure、审计 86 PASS/0 FAIL/0 WARN。 | 2026-11-24 |
| U2 | 高曝光低 CTR 页 title/description 改写（5 页 × 5 语） | 内容/CTR | 按 query 级证据重写 `alternatives-to-cpu-z`、`alternatives-to-widgetsmith`、`alternatives-to-assistive-touch`、`pillar-budget-expense-tracker`、`pillar-cpu-temperature` 的 frontmatter `title`/`description`：EN 主词对齐 `cpu z alternative` / `apps like widgetsmith for android` / `assistive touch alternative` / `best budget app for android` / `cpu temperature monitor`，id/ms/th/zh 按 `SEO-KEYWORDS.md` 本地词同源改写；title ≤60、description ≤160，URL/H2/正文零改动；25 个文件全部断言通过。12 月同口径 GSC 复测这 5 页 CTR 与点击。 | 2026-11-30 |
| G23 | 应用页六角度正文（5 语，55 页） | 内容/CTR | `_data/app_angles.yml` 每 App 新增 `what`/`why` 两角度（11 × 5 = 55 组），与既有 audience/usage/free/limits 合成六问六答；`_layouts/app.html` 渲染六块，五语 `ui.yml` 补 `app_angle_what`/`app_angle_why` 标签。所有文案只用现有描述、限制与 FAQ 事实，不编造；实测 55/55 页六标题齐全，渲染页 6 个角度项。12 月 GSC 应用页点击与排名验收。 | 2026-11-30 |
| U3 | Glossary 泛 Head 词止损（description 改写，8 页） | 内容/CTR | 原方案的页内 CTA 不改变 SERP 点击，改为 **只改 description、不动 11-21 已验证的标题**：筛选展现 ≥200、排名前 15、CTR <1% 的 8 个术语页（EN floating-window/crosshair/nothing-ui、id assistive-touch/floating-window、th galaxy-one-ui/assistive-touch、zh assistive-touch），合计 6203 展现 / 22 点击（0.35%）。新摘要写入查询词、平台、权限/用法与解决型示例，只用页面已有事实；description ≤160，title/URL/正文零改动。12 月同口径 GSC 验收 CTR 与点击。 | 2026-11-30 |
| U4 | 剩余高曝光低 CTR 文章页 title/description 改写（3 组 × 5 语） | 内容/CTR | 原定 id/zh 支柱页/App 页已无 ≥300 展现的未处理目标（高曝光低点击集中在已由 U3 处理的术语页），改把同一 SERP 文案杠杆用于剩余 3 个 EN 文章家族：`best-cpu-monitor-phone-temp`(538 现/5 击/0.93%)、`alternatives-to-crosshair-master`(475/5/1.05%)、`pillar-system-monitor-apps-android`(409/7/1.71%)，合计 1422 现 / 17 击（1.20%）。15 个文件按 query 意图与本地词库同源改写 title/description，title ≤60、description ≤160，URL/H2/正文零改动；`href` 成环由 88/88 门禁确认 0 异常。12 月同口径 GSC 验收 CTR 与点击。 | 2026-11-30 |
| G20 | FAQ 可见问句 h3 结构化（全站） | 结构化/AI | 4 个 layout（app-list / app / glossary / release-note）把可见问题行从 `<p class="faq-q"><strong>Q</strong></p>` 改为 `<h3 class="faq-q">Q</h3>`；`_plugins/faq_index.rb` 把文章 `**Q**` 也渲染为同类 h3（`### Q` 保持 h3），`id="faq-N"` 锚点不变；CSS 去掉失效的 strong 规则并显式走 `--font` 令牌。五语 FAQ 问句原本就以问号结尾，标题文本零改动。实测产物：2130 个 h3 FAQ 标题分布于 605 页、0 个遗留 p.faq-q；抽检首页/应用/文章/术语页的可见标题与 FAQPage `Question.name` 逐字一致；D11 锚点 2988 内链 0 failure、88/88 PASS。U5 可直接承接。 | 2026-11-30 |
| U1 | GSC 请求编入索引（T-33，11 月批次） | 收录/人工操作 | 2026-11-30 自动提交受 Google 登录墙与 OAuth token 仅 `webmasters.readonly` 限制未执行；2026-12-01 用户已手动「网址检查 → 请求编入索引」提交 15 个 URL：`/faq/`、`/zh/faq/`、`/id/faq/`、`/ms/faq/`、`/th/faq/`，`/docs/` 及 4 语变体，`/posts/pillar-money-tracker/` 及 4 语变体。首页与 Glossary 的改动仍由 CI IndexNow 承接，不重复手动。GSC 最终收录状态待 12 月复测回填 `SEO-METRICS.md`。 | 2026-12-01 |
| G28 | 首页多模块骨架（C6.3） | 内容结构/AI | `_layouts/app-list.html` 重排为 3 个语义 section：`#what`（介绍要点）、`#compare`（应用概览，复用 `app_angles_title` 作标题）、`#faq`（原 FAQ 区块）；不新造内容、不改 slogan、不改 URL/schema。保持原展示顺序：应用概览（`compare`）→ 介绍要点（`what`）→ FAQ（`faq`），只增加语义 section 包装；五语 `home_intro_end` 的「上方列表」文案保持原文。产物实测 EN/ZH/Meow 首页均为 `compare → what → faq` 三模块且标题复用现有文案；完整构建 680 页、Pagefind 5 语索引、88/88 PASS、htmlproofer 681 文件/2988 内链 0 failure。D21 视觉回归未运行（环境无 `npm`）；C6.3 外部报告复测待跑。 | 2026-12-01 |
| T-25 | 悬浮窗与辅助触控原理五语指南 | 内容/原理层 | 新增 `floating-window-assistive-touch-principles` EN/zh/id/ms/th 五语同骨架指南：以 WindowManager 覆盖层与 AccessibilityService 动作为主线，补齐权限边界、触摸透传、遮挡与隐私核对；14 个锚点、10 个 FAQ H3、7 张表五语一致，无手写 TOC 与手写相关文章列表，父应用页和相关帖子由 tag/`app_icon` 自动匹配。封面 1920×1080 WebP；完整构建 695 页、Pagefind 46139 词、hreflang 695 页无失败、sitemap 695 loc、htmlproofer 696 文件/4032 内链 0 failure、site_audit 88 PASS/0 FAIL/0 WARN、perf_budget 6 PASS。 | 2026-12-01 |
| T-45 | 预算管理失败原因五语指南 | 内容/原理层 | 按 11 月 GSC 预算簇（79 词 / 1352 展现 / 0 点击；`budget management` 1013 展现 / pos 56.4）新增 `budget-management-why-it-fails` EN/zh/id/ms/th 五语同骨架指南：真实流水定线、非月度支出排队、缓冲与复盘节奏、周期与结转、超支修复和工具边界。12 锚点、9 个 FAQ H3、6 张表五语一致，无手写 TOC 与手写相关文章列表，父应用页和相关帖子由 tag/`app_icon` 自动匹配。封面 1920×1080 WebP 已补；五语文章检查 FAIL=0/WARN=0；完整构建 700 页、Pagefind 46713 词、hreflang 700 页无失败、sitemap 700 loc、htmlproofer 701 文件/4047 内链 0 failure、site_audit 88 PASS/0 FAIL/0 WARN、perf_budget 6 PASS。 | 2026-12-01 |
| T-46 | best-only-clock-flip 五语 title/description 查询意图改写 | 内容/CTR | 按 11 月 GSC `flip clock app` 46 展现/1 点击/CTR 2.17%/pos 9.02，把五语 title/description 从品牌抒情改为查询优先；EN title 改为 `Flip Clock App for Android: Only Clock Review (2026)`，zh/id/ms/th 同步本地词。URL/H2/正文结构/图片不变；顺手清除中文正文原有 AI 套话「换句话说」。五语 check_article FAIL=0/WARN=0，完整构建 700 页、Pagefind 46714 词。 | 2026-12-01 |
| T-47 | clock-widget-android-flip-digital 五语指南 | 内容/长尾 | 按 11 月 GSC `flip clock widget android` 12 展现/1 点击/CTR 8.33%/pos 5.83 及同簇 3 个长尾词，新增 EN/zh/id/ms/th 五语同骨架指南：小组件与全屏分工、三种风格、摆放、翻页选择、Only Clock 能力与边界、实时更新机制、可读性/电量、搜索意图与 FAQ。11 H2、9 FAQ H3、11 锚点、7 表五语一致，无手写 TOC 与手写相关文章列表，父应用页和相关帖子由 tag/`app_icon` 自动匹配。封面 1920×1080 WebP 已补；五语 `check_article.py` FAIL=0/WARN=0；完整构建 705 页、Pagefind 47264 词、hreflang 705 页无失败、sitemap 705 loc、htmlproofer 706 文件/4060 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS；视觉回归因环境无 npm 跳过。 | 2026-12-01 |
| T-48 | Meow Todo 应用页 schedule planner 意图改写 | 内容/CTR | 11 月 GSC `schedule meow` 72 展现 / 0 点击 / 排名 4.1，query×page 确认落地 `/apps/meow-todo-list/`；原 title `Meow Todo List and Task` 未接住 schedule/planner。新 title 改为 `Meow Todo List: Android Schedule Planner and To-Do List`，description 改为 schedule planner + to-do list task manager + days/weeks/months + subtasks/reminders/calendar view（160 字符）；URL/H2/正文结构不变。完整构建 705 页、产物 meta 抽检通过、site_audit 88 PASS / 0 FAIL / 0 WARN、htmlproofer 706 文件/4060 内链 0 failure、perf_budget 6 PASS。12 月 GSC 复测该词 CTR 与点击回填。 | 2026-12-02 |
| T-49 | subtask-definition-examples-guide 五语指南 | 内容/长尾 | 按 11 月 GSC `subtask` 词族 227 展现 / 0 点击 / 均位 55.8、术语页 258 展现 / 0 点击，新增 EN/zh/id/ms/th 五语同骨架指南：定义、三层区分、学习/工作/生活例子、四步拆解法、使用边界、常见误区、Meow Todo List 子任务、搜索意图与 FAQ。初稿中的多语言词义对照节及对应翻译 FAQ 已按用户反馈删除，正文只保留概念与方法主线；词库同步移除 `subtask meaning` 登记。11 H2、8 FAQ H3、11 锚点、6 表五语一致，无手写 TOC 与手写相关文章列表。封面及响应式变体已到位；五语 `check_article.py` FAIL=0/WARN=0；完整构建 710 页、Pagefind 47765 词、hreflang 710 页无失败、sitemap 710 loc、htmlproofer 711 文件/4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS；产物五语 meta/canonical/hreflang 抽检通过。12 月 GSC 复测 `subtask` 词族与术语页 CTR/点击后回填。 | 2026-12-02 |
| T-50 | pillar-habit-tracker-apps-android 五语 title/description/首屏改写 | 内容/CTR | 11 月 GSC 该 Pillar 家族 68 展现 / 2 点击 / CTR 2.94% / 均位 18.7，EN 页 48 展现 / 1 点击 / pos 24.5；`best habit tracking apps android` 等 6 个变体均落在 EN 页但 0 点击。EN title 改为 `Best Habit Tracker App for Android 2026: Streaks and Widgets`，ID/MS 原标题超 60 字符已收敛，五语 description 150–160；首屏前置 Android、免费核心、连续天数、小部件、提醒、离线与 CSV。URL/H2/H3/正文结构不变，`last_modified_at` 更新为 2026-12-02。五语 `check_article.py` FAIL=0/WARN=0；完整构建 710 页、Pagefind 47774 词、hreflang 710 页无失败、htmlproofer 711 文件/4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS；产物 meta 抽检通过。12 月 GSC 复测 Best 词族 CTR、点击与排名后回填。 | 2026-12-02 |
| T-51 | Habit Streak 术语页五语 title/description 修复 | 元数据/CTR | 11 月 GSC streak 术语页 3 语 33 展现 / 0 点击 / 均位 18.5，`habit streak` 查询 pos 5.3–7.5 零点击；EN/ID/MS 描述存在 `habit.Meow` / `nya.Meow` 缺空格且描述过短。EN title 改为 `Habit Streak: How It Works, How to Count and Restart`，zh/id/ms/th 同步本地化 how it works / 计算 / 断签 / 重新开始意图；五语 description 150–160，正文 H2/H3 与 FAQ 未动。五语 `check_article.py` FAIL=0/WARN=0；完整构建 710 页、Pagefind 47774 词、hreflang 710 页无失败、htmlproofer 711 文件/4078 内链 0 failure、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS；产物 meta 抽检通过。12 月 GSC 复测 `habit streak` 词族与术语页 CTR/点击后回填。 | 2026-12-02 |
| T-52 | 4 个风格/UI 术语页补 `app_slug` 内链承接 | 内容/CTR | 12 月 GSC `query×page` 与 `country×page` 定位：`nothing ui`(694)/`nthing ui`(727)/`nothing phone ui`(158)/`material you`(291)/`ios glass`(93)/`one ui`(86) 等泛 Head 词集中落在 `what-is-nothing-ui`、`what-is-galaxy-one-ui`、`what-is-material-you`、`what-is-ios-glass` 四个术语页；这 4 词 × 5 语共 20 页因缺 `app_slug`，`_layouts/glossary.html` 的「解决方案」与「相关指南」两块 CTA 从未渲染（12 月合计 6405 展现 / 12 点击 / CTR 0.19%，11 月 2802 展现 / 11 点击 / 0.39%，曝光翻倍、CTR 腰斩）。而 `_apps/one-widget.md` 与 `_data/app_angles.yml` 明确记载 One Widget 恰以 Glass iOS / Material You / Galaxy One UI / Nothing 四种风格为卖点并已回链这 4 个术语页——「无对应产品」的前提不成立，属内链承接缺口而非 SERP 文案问题。仅补 frontmatter `app_slug: one-widget`（20 文件，title/description/URL/H2/正文零改动），激活既有 layout 的 Manual + One Widget App + Pillar 选型页 CTA；五语产物抽检 20/20 均含 `glossary-solution`、`glossary-guides` 与正确语言前缀的 App/Pillar/Manual 链接。完整构建 710 页、Pagefind 47801 词、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS、htmlproofer 711 文件/4078 内链 0 failure。三 EN 支柱页（+8498 现 / −45 击）与美国市场（12235 现 / CTR 0.53%）经 `query×page`/`country×page` 核对无缺链或模板缺陷——下降来自泛 Head/prompt 词排名 8–17 位与 131 条 `#锚点` 行（3727 现 / 0 击）分流，已由「去锚点页族」口径承接，不对这三页盲目二次改 title/description 或加链接块。1 月同口径 GSC 复测这 4 术语页与相关 App/Pillar 页 CTR、点击后回填 `SEO-METRICS.md`。 | 2026-12-29 |
| T-53 | Release Notes 常态化 + App 页「最近更新」摘要 | 内容/新鲜度 | 核实 `seo/data/*_release_note` 与 55 个生成页逐字一致（0 diff），确认单一数据源可信；升级生成器 `skills/release-notes/scripts/update_release_notes.py`，按语言写入 `latest_version` 与 `latest_changes`（最新版本 + 最多 3 条顶层变更、跳过「- 」子项）到 Release Note frontmatter，重跑生成全部 55 页（仅新增 frontmatter 字段，正文 0 改动）；`_layouts/app.html` 按 `site.lang` 从对应语言 `release_notes*` 集合以 `app_slug` 取该 App 的 Release Note，渲染「最近更新 + 版本号 + 变更列表 + 版本历史入口」，五语 UI 在 `_data/ui.yml` 补 `app_recent_update`/`app_release_history`，CSS 全走设计令牌。此后每次发版只需重跑生成器，App 页摘要自动同步、无需手改生成物。五语 55/55 App 页产物抽检版本与 1–3 条变更齐全；完整构建 710 页、site_audit 88 PASS / 0 FAIL / 0 WARN、perf_budget 6 PASS、htmlproofer 711 文件/4078 内链 0 failure；D12 视觉回归因环境无 npm 跳过。1 月同口径 GSC/GoatCounter 复测 App 页与 Release Note 页点击、访问后回填 `SEO-METRICS.md`。 | 2026-12-29 |

## 3. 持续执行 / 延续项

| 编号 | 优化项 | 分类 | 结论 | 状态 |
|---|---|---|---|---|
| T-40 | 复制已验证内容模式「竞品替代 + 平台限定 + 2026 年度词」，不用 Glossary 硬打 Head 大词 | 内容 | 机制已落地，并入 T-25 长尾内容持续执行 | ♻️ |
| T-43 | 在线工具 | 内容/工具 | 暂缓，不落地工具内容与页面（2026-11-18 用户决定先删除已落地工具形态，视数据再议） | ⏸️ |

## 4. 已并入硬门禁（不再单列待做）

- T-26（Glossary FAQPage 随结构化数据维护）
- T-27（标签一致性由 D19 校验）
- T-28（Glossary ⇄ App 回链由 D11 校验）
- D1（审计脚本落盘 + 接入 CI + 维度化重构：2026-11-22 将 `SITE-AUDIT.md` §5 内嵌的 D01–D22 脚本抽为 `scripts/site_audit.py` 单一权威副本，加 FAIL 退出码 1；CI `pages-deploy.yml` 在 `Test site` 后新增 `Audit site` 步骤调用同一脚本。同日按用户要求把散乱的 D 编号检查重构为 **8 大维度**（BLD/I18N/META/CONTENT/LINK/A11Y/DESIGN/HYGIENE）+ 稳定规则 ID（如 `I18N-05`、`DESIGN-02`）+ `Auditor` 注册表结构；脚本按维度分组输出每条规则的名称与结果及小计；`SITE-AUDIT.md` §3/§4 同步重写为同 8 维度规则表，§4.9 规定新增规则必须落位到对应维度函数与小节，§0/§5/§7/§8 全部改为维度口径。重构后 83 项检查与原版一一对应、无遗漏；本地验证：语法编译通过、正常退出 0、注入 FAIL 退出 1；完整构建通过、htmlproofer 0 failure、workflow YAML 合法）
- D5（`i18n_postprocess.py` 解析级加固：2026-11-23 增加 hreflang 属性与 sitemap URL 的 XML/HTML 转义、注入成功校验（无 `</head>` 或 sitemap XML 非法则 FAIL 退出 1）、缺 EN 组/单语言组质量日志与告警；纳入审计 I18N-21（XML 良构）/ I18N-22（每 URL 恰 1 条 x-default）/ I18N-23（注入块唯一）。完整构建 680 页产物验证三条新规则全 PASS，hreflang 块各 1 个、sitemap 可解析）
- D6（CWV / 性能门禁：PSI API 返回 HTTP 429 配额耗尽，本次无法取得真实 CWV 分数，按红线不臆造数字；改为落地可复现的静态性能预算 `scripts/perf_budget.py`——首页 HTML ≤100KB、主 CSS ≤80KB、单图 ≤400KB、首页引用图片 ≤10MB、JS/CSS ≤8、head 同步脚本=0，CI 新增 `Perf budget` 步骤并纳入 `SITE-AUDIT.md` §0 第 4 步。本地 6/6 PASS。**真实 CWV 仍待 PSI 配额恢复后按 §6 人工补测**，不用本脚本替代）
- D8（`posts-lastmod-hook.rb` 技术债治理：2026-11-23 把每文档一次 `git log` 改为整仓一次批量解析（2348 文件缓存为 first/last 日期映射）、fallback 路径用 `Shellwords.escape` 转义、改为 `||=` 保护 front matter 手工值。**未收窄到只注册 `:posts`**：apps 11×5 无显式 `date`，产物 `datePublished`/`dateModified` 依赖 `:documents` hook，收窄会使每次构建日期 churn。实测手工 `last_modified_at: 2026-11-05` 未被 git 的 11-18 覆盖，app 日期维持 09-16/11-21）
- D12（视觉回归自动化：2026-11-23 把 D21 一次性多视口探针固化为 Playwright 测试。`package.json` + `playwright.config.js` + `tests/visual/layout.spec.js`，四视口 375/768/1024/1920 × 七类页面（首页/应用/文章/FAQ/标签/术语/Docs）共 28 项，断言无横向溢出（`documentElement.scrollWidth ≤ clientWidth + 1`）、H1 唯一、header/footer/main 可见、导航可达、无 pageerror；测的是已构建 `_site/`，用 `npm run test:visual` 一键运行。CI 加 `Visual regression (D12)` 步骤配合 Node 20 + Playwright 安装，`SITE-AUDIT.md` §0 第 5 步改为该命令，D21 不再是脚本外人工项。**踩坑**：必须在 `load` 后测，若用 `domcontentloaded` 会在 CSS 未加载时假性报 8 处 overflow——实际是 `.shots__track`/表格的 `overflow-x:auto` 尚未生效；另单线程静态服务器并发会连接重置，故 `workers: 2`。本地 28/28 PASS）
- D14（清理遗留配置：核实 `.gitmodules` 声明的 `assets/lib` 子模块在 git index 中**无 gitlink 条目**、目录也不存在，纯 Chirpy 模板残留，已删除；CI checkout 中注释掉的 `submodules: true` 及 Chirpy Starter 链接注释一并删除；`.gitignore` 的 `_sass/vendors` 与 `assets/js/dist` 两目录均不存在且无构建/源码引用，已移除；`AGENTS.md` §11 的子模块描述同步改为「无 git submodule」。清理不影响构建与产物）
- G01（WebSite JSON-LD W3C error 修复：5 语 `_config*.yml` 的 `social.links` 从 `[{name,url}]` 对象数组改为绝对 URL 字符串数组（`https://spacemanmeow.com{,/zh,/id,/ms,/th}/privacy|terms`）；页脚所需带名称链接移到新增 `social.footer_links` 字段。`jekyll-seo-tag` 将 links 原样输出为 `sameAs`，故 error 与 NoType warning 一并消除。本地产物用 `inspect-schema.py` 实测 errors 3→0 / warnings 3→0，仅剩 1 条 info 建议）
- G02（页脚补主体信息：`footer.html` 版权行改用 `site.social.name`（SpacemanMeow），补 `<span class="copyright__updated">` 显示本地化 `updated_label` + 页面 `last_modified_at` 前 10 位（兼容 front matter 字符串与 git hook 的 Time 对象），链接改读 `social.footer_links`（隐私/条款/邮箱）。五语页脚四项可见，未引入 ICP/工商全称）
- G05a（首页/应用列表页 FAQ：`ui.yml` 五语各加 13 个 `home_faq_*` 键（标题 + 6 组真实问答，内容为免费/无需账号/平台支持/数据导出/反馈渠道等可核对事实）；`_layouts/app-list.html` 输出 6 条 `<details>` 可见问答 + 复用 `faq-jsonld.html` 输出 6 条 FAQPage schema；`main.css` 新增 `.home-faq__*` 样式全部走设计令牌。五语首页实测 6 可见 / 6 schema 一致）
- G05c（术语词条 FAQ：`ui.yml` 五语各加 4 个 `term_faq_*` 键；`_layouts/glossary.html` 在 solution/guide 区块后输出 2 条可见 FAQ + FAQPage schema，复用 `home-faq` 样式。术语页实测 2 可见 / 2 schema）
- G05d（发布说明 FAQ：`ui.yml` 五语各加 4 个 `release_faq_*` 键；`_layouts/release-note.html` 输出 2 条可见 FAQ + FAQPage schema。发布说明页实测 2 可见 / 2 schema）
- G05e（应用页 FAQ 一致性核对：五语 55/55 应用页均有非空 FAQPage schema，符合 G05 分类口径，无需新增）
- G03（首页补正文：`ui.yml` 五语各加 7 个 `home_intro_*` 键（结论式导语 + 3 条要点 + 结尾指引）；`_layouts/app-list.html` 在应用列表前加语义化 `.home-intro` 区块；`_includes/app-card.html` 展示 front matter 已有的 `app.description` 真实功能细节（不编造）；`main.css` 新增样式全走设计令牌。本地实测 `main` 文本字符：EN 5348 / ID 5381 / MS 5431 / TH 4700 / ZH 2714（中文字符密度高，语义量对等），均较基线 1300 大幅提升；不做 SSR）
- G06（补数据/事实支撑：五语首页 `home_intro_p2` 改用具名 App 的真实数字——One Widget 500+ 小组件、Meow Habits 500+ 图标、Meow Money Manager 400+ 图标；中文文章补 500+ / 400+ 图标事实。仅使用应用页已有数字，未引入 `over a decade` 等未经核对说法；G11 五语 subtitle 继续保留原始 slogan。验收：CONTENT-12 PASS，首页 5/5 含数字点、中文文章/应用页 35 页含本地化数字。）
- G07（摘要 + 多角度：**全部完成**。首页要点此前随 G03 完成；`_layouts/app.html` 新增 `.app-angles` 区块，11 App × 5 语共 55 页均输出「适合谁 / 怎么用 / 是否免费 / 有什么限制」四个小标题。`_data/app_angles.yml` 按五语独立维护 220 条**逐条直接回答标题**的短句，只用应用页已有事实；曾尝试按 FAQ 索引复用答案，但标题与答案对不上，已全部改为独立文案。验收：CONTENT-13 PASS，55/55 页四标题齐全；五语实测标题与答案语义匹配。）
- G11（**未落地，已回退**：曾把五语 `_pages/index.md` subtitle 改为结论首句，但用户 2026-11-23 明确要求保留原始 slogan，已从 HEAD 完整恢复五个文件、`subtitle` 与 HEAD 一致。GEO 的结论前置改由应用列表下方的要点区承担，不动 slogan。任务从 `SEO_DONE.md` 移除并恢复到 `SEO-PROGRESS.md` §2.G 待做）
- G13（降 Download 关键词密度：**仅中文保留差异化按钮文案** `Android 下载`/`iOS 下载`；EN/ID/MS/TH 按用户 2026-11-23 要求删除新增的 `download_android`/`download_ios` 翻译键，商店按钮由 `_includes/store-buttons.html` 回落到各自 `download` 文案，不瞎增加翻译）

## 5. 内容形式规划判断逻辑（已验证依据）

> 对应待办见 `SEO-PROGRESS.md` §2（A4/A5/B2/B3/B4/B6/E5/E1/E6/E7）。本节保留判断依据供查阅。

- **第一梯队｜已有资产改造（ROI 最高）**
  - **Glossary 术语表**：11 月已验证需求（约 1736 展现仅 2 点击）。定义型词不随热点衰减、AI 引用友好 → 对应 B2 / E4。
  - **Release Notes 更新日志**：55 页（11 App × 5 语）近乎零流量 → 对应 A5 / E3。
  - **标签 / 主题聚合页**：`/search` +1000% 说明缺聚合入口 → 对应 A4。
- **第二梯队｜静态站友好新形式**
  - **结构化对比矩阵页**（非文章）：易拿 featured snippet 与 AI 引用 → 对应 B4。
  - **独立 FAQ 问答页**：承接 `what is / how to / which app` → 对应 B3。
  - **可下载资源 / 模板页**：收藏与外链属性强 → 对应 E5。
  - **场景 / 问题解决页（use-case）**：竞争小、意图精准、生命周期长 → 对应 B6。
- **第三梯队｜暂缓**：榜单目录页（薄内容风险）、年度数据报告（外链 magnet 但维护成本高）、视频 / 播客（静态站不适配）。
- **执行原则**：每新增一种形式要 ×5 语言，优先复用现有集合（`_glossary*` / `_release_notes*` / `_pages*`）与模板；非英语骨架与 EN 同序、内链带 `/<lang>/` 前缀、hreflang 成环，并入 D11/D19 门禁。

## 6. 历月完成记录

### 2026-11

5 语预算对比文、习惯机制深对比文、清单应用深对比文三批 5 语发布；id/th/ms 全量交付收尾；文章达 69/语、术语 27/语；Release Note 55 页上线；`page.lang` 与 GSC 输出路径等口径修正。

> 逐任务执行记录（含每组的关键词命中数、升权词、alt 去重数等）见 git 历史与 `SITE-AUDIT.md` §8；数量口径以文件系统实测为准。
