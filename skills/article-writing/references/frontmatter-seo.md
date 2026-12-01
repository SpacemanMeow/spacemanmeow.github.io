# Front matter、标签、封面与 SEO/GEO

## Front matter 必填字段

文章（post/guide/docs）按 `AGENTS.md` §5：

| 字段 | 规则 |
|---|---|
| `date` | `YYYY-MM-DD HH:MM:SS +0800`，只出现在 front matter |
| `title` | ≤60 字符，差异化，含目标词，不堆营销话术 |
| `description` | 150–160 字符，含品牌与主词；不得有裸 `&`，必要时写 `and` 或 `&amp;` |
| `layout` | `post` / `guide` / `docs`；三者目录均由 `auto_toc` 自动生成，正文不手写 TOC；docs 另需 `doc_order`/`doc_app` |
| `tags` | 至少 1 个规范产品标签；五语统一英文品牌名 |
| `image` 或 `cover` | 文章头图路径；文件名 slug 与封面一致时可用默认 `image:`，否则显式写 `cover:` |
| `app_icon` | 相关 App 图标，便于 app⇄文章双向内链 |
| `lang` | `en` / `zh` / `id` / `ms` / `th`，与目录一致 |
| `last_modified_at` | `YYYY-MM-DD`；只改日期不算新鲜度，必须伴随真实正文改动 |

Glossary：`layout` / `title` / `description` / `tags` / `lang`，文件命名 `what-is-*.md`。
Page：`layout` / `permalink` / `nav` / `lang` / `description`，非 EN 页面必须有 `permalink: /<lang>/.../`。

## Tags

- 产品白名单（五语统一英文，来自 `_includes/tag-groups.html`）：`Meow Todo`、`Meow Habits`、`Meow Money`、`Meow Mood Diary`、`Meow FM`、`Only Clock`、`One Widget`、`Crosshair Aim`、`System Monitor`、`CPU Monitor`、`Floating Assistant`。
- 类型/泛标签白名单：`Android`、`Best Apps`、`Comparison`、`App Roundup`、`Alternatives`、`Alternatif`、`Aplikasi Terbaik`、`Best App`、`Top`、`2026`。
- 每篇至少 1 个规范产品标签，否则相关文章会跨品类（D19 硬门禁）。
- 不写 `CPU 监测`、`技术解析` 等中文自造标签，也不写 `Meow Mood`、`Meow Todo List`、`To Do List` 等变体。
- 标签四层结构：app / 品类 / 类型 / 竞品。泛标签由 `_includes/related-posts.html` 跳过，不用于相关文章匹配。
- 同主题文章保持收敛：CPU Monitor 通用三标签为 `[CPU Monitor, CPU Temperature, Android]`，不要随意新增不一致标签；`Best Apps`、`App Roundup`、`Comparison` 只在对应页型使用。

## 封面

- 原图：`assets/images/covers/<slug>.webp`，1920×1080 WebP，必须提交 git。
- `<slug>` = 文章文件名去掉 `YYYY-MM-DD-` 前缀和非 EN 语言后缀（如 `-zh`）；同一篇文章所有语言共用一张图。
- 缩略图 `<slug>-640.webp` / `<slug>-1280.webp` 由 `skills/cover-images/scripts/generate_thumbs.py` 构建前生成，gitignore，不提交。
- 列表卡片用 `-640`/`-1280`/原图的 `srcset`，`loading="lazy"`；文章头图用原图 + `fetchpriority="high"`，不加 lazy。
- 换封面后必须重新构建，预览服务器只读 `_site/`。
- 参考同系列图时只保持风格语言（材质、光线、信息密度），不要高度相似；配色与主体元素应更换，避免看起来像复刻。

## SEO / GEO

- title ≤60；description 150–160，保留年份与 2–4 个目标词，事实性而非营销话术。
- 关键词化 alt 必须唯一；图片行序与 EN 骨架一致。
- 每篇新内容必须接入 app⇄文章双向内链，并检查 `image:` 与对应 app `icon`。
- H2 首段写定义/结论 + 原文已有数字 + 适用边界；中文 150–300 字，前 150 字内出现核心结论。
- FAQ 使用可见问句 H3，答案与 JSON-LD 的 `FAQPage.Question.name` 逐字一致；文章 FAQ 由 `_plugins/faq_index.rb` 构建时索引。
- 官方/标准外链只补已核验来源并带年份；不要编造来源。
- 结构化数据（Article / FAQPage / BreadcrumbList / SoftwareApplication）由模板生成，不要手写重复 markup。
- Jekyll 静态站不做 SSR；不为 GEO 分数新建 `llms.txt`；不堆关键词，不编造数据/案例，不声称排名或引用一定提升。
- 海外工作室场景不写 ICP/工商全称等不适用信息；不主动声明“我不能做什么”。

## 内链

- EN 内链用 `/...`；非 EN 内链用 `/<lang>/...`，如 `/zh/glossary/...`、`/zh/apps/cpu-monitor/`。
- 非 EN 正文不得出现 EN 内链；EN 正文不得出现非 EN 前缀。
- 同 tag 的站内文章与父 app 页由 `related-posts.html` 自动匹配，不在正文手写“延伸阅读/相关文章”列表；`guide.html`、`post.html`、`docs.html` 均已 include。术语页等非 posts 内链按需手写。
- 不手工改 hreflang、canonical、sitemap；由 `scripts/i18n_postprocess.py` 自动注入。
