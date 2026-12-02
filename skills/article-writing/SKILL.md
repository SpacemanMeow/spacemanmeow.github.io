---
name: article-writing
description: 在新增或修改 spacemanmeow.github.io 的文章、指南、术语页以及 seo/drafts/ 草稿时使用；覆盖关键词查重、front matter、中文写作风格、SEO/GEO 结构、双语同源、封面命名、校验与发布前流程。只要任务涉及写文章、写 post、写 guide、写术语页或草稿，就先调用本 skill。
---

# 文章写作与校验

## 强制触发

以下任务开始前先读取本 skill：

- 新增或改写 `_posts/**`、`_glossary*/**`、`seo/drafts/**` 中的文章、指南或术语页。
- 用户提出“写文章、写 post、写指南、写草稿、补 FAQ、改写文章、扩写正文”等请求。
- 为文章准备 front matter、title/description、tags、cover、内链或关键词覆盖。
- 在 5 语之间同步一篇文章，或按 EN 骨架补写非 EN 版本。

## 权威顺序

发生冲突时按以下顺序取口径：`seo/SITE-AUDIT.md`、`seo/SEO-I18N-PLAYBOOK.md`、实际代码与配置、`AGENTS.md`、本 skill。`seo/SEO-PROGRESS.md` 等台账里的数量可能滞后，以文件系统实测为准。

## 标准工作流

1. **判定页型与语言**：确认 post/guide/docs/glossary、目标语言与 slug。非 EN 是同一篇文章的语言版本，不是另写一篇。
2. **查词库与草稿**：读 `seo/SEO-KEYWORDS.md` 对应 App × 语言小节，确认目标词和覆盖状态；新文先写进 `seo/drafts/`，该目录被所有 config exclude。
3. **定骨架**：先定 EN 标杆；非 EN 从 EN 同名文章逐行本地化，保持 H2/H3 层级、图片行序一致。目录由布局从 `h2[id]` 自动生成，正文不手写 TOC。
4. **写 front matter**：按 `references/frontmatter-seo.md` 填字段；title ≤60 字符，description 150–160 字符且无裸 `&`；tags 至少含 1 个规范产品标签，五语统一英文品牌名；封面 slug 与文章文件名一致。
5. **写正文**：按 `references/writing-style.md` 执行；中文不靠空格分词，不写正文时效自述，不用模板式 AI 衔接；H2 首段先给可直引结论，官方来源写进句子。posts/guides 不写跨语言词义对照表或翻译解释 FAQ，概念直接用当前语言解释。
6. **SEO/GEO**：FAQ 使用可见问句 H3，答案逐条自洽；只引用已核验官方来源，不编造数据/引用/案例；不为 GEO 分数扭曲文案，不创建 `llms.txt`。
7. **封面**：原图为 1920×1080 WebP，放 `assets/images/covers/<slug>.webp`。视觉风格与同系列一致即可，配色和元素要换，不做高度相似复刻；缩略图由构建生成，不提交。
8. **自检**：运行 `python3 skills/article-writing/scripts/check_article.py <draft-or-post.md>`，FAIL 必须清零。
9. **构建与验收**：源文件改动后跑 `SKIP_PAGEFIND=1 bash scripts/build.sh`；发布前跑 `JEKYLL_ENV=production bash scripts/build.sh`、`python3 scripts/site_audit.py`、`bundle exec htmlproofer _site --disable-external --ignore-urls "/^http:\/\/127.0.0.1/,/^http:\/\/0.0.0.0/,/^http:\/\/localhost/"`，必要时跑 `npm run test:visual`。
10. **收尾**：更新 `SEO-KEYWORDS.md` 覆盖列、`SEO-I18N-PROGRESS.md` / `SEO-PROGRESS.md`、`SITE-AUDIT.md` §8；用户确认后才发布。GSC“网址检查 → 请求编入索引”由用户手动提交，不自动化。

## 详细规则

- `references/writing-style.md` — 中文空格、AI 味、结论句、事实与来源口径。
- `references/frontmatter-seo.md` — front matter、tags、封面、SEO/GEO、关键词与内链。
- `references/i18n-workflow.md` — 五语同源、术语表、alt、内链前缀、构建合并与新语言红线。
- `references/validation.md` — 校验命令、常见失败、台账与发布边界。

## 相关 skill

先本 skill，再按需读取 `i18n-rules`、`cover-images`、`seo-research`、`seo-audit`、`site-build-deploy`。本 skill 不替代这些 SOP，只负责把写文章的路径串起来。

## 自动调用约定

在本仓库中，任何文章写作任务都视为触发本 skill。开工说明中写明“先加载 article-writing skill”；写完必须运行 `scripts/check_article.py`，不得把基础检查留到后续任务。
