# 五语同源工作流

权威来源：`seo/SEO-I18N-PLAYBOOK.md` §1（14 条红线）、§3.6（单篇跨语言新增）、§7（历史坑）。本文件是写文章时的快速索引。

## 14 条红线摘要

1. 无明确重定向计划，不改已发布 URL/permalink。
2. hreflang 必须成环，`x-default` 指向英文；由脚本自动生成，不手改。
3. 集合按语言分离：`apps` / `apps_zh` / `apps_id` / `apps_ms` / `apps_th`。
4. `exclude` 不支持 `!ruby/regexp`，`*` 不跨 `/`；英文 App 目录写 `_apps/`（带尾斜杠），文章写 `_posts/1*`/`_posts/2*`。
5. 模板按构建级 `site.lang` 分支，绝不用 `page.lang` 拼 URL。
6. 非 EN 是同一篇文章的语言版本，不是另写一篇。
7. 覆盖所有页面类型，不只是文章。
8. 改动后做全站审计。
9. 各语言功能/术语保持一致。
10. 插图共享同一张源图，只本地化 alt。
11. 非 EN 骨架/目录/插图位置严格跟随 EN（D17/D18）。
12. App 标语非 EN 长度 ≤ EN 的 1.5 倍，不引入新数值规格。
13. 站点标语可见宽度 `w ≤ 60`，且不超过英文长度。
14. Release Note 由生成器产出，不手改。

## 单篇跨语言新增 SOP

1. 先定 EN 标杆：固定 H2/H3 层级、结构块序列、图片插入行序；目录由布局从 `h2[id]` 自动生成，不手写 TOC。
2. 词库先登记借词概念词，标“已覆盖”；词库与内容同批完成。
3. 各语言从 EN 骨架逐行本地化；某语言词表缺失先补词表再写文。本地化是内容等价表达，不是词形互译；不新增跨语言对照表或翻译 FAQ。
4. 各语言 glossary 同步新增同名概念页，内链用 `/<lang>/glossary/...`。
5. 本地竞品只补目标市场真实存在且 App 不具备功能不写。
6. 校验：完整构建 + `python3 scripts/site_audit.py` + htmlproofer，确认 D03/D09/D17/D18/D19 无 FAIL，再同步台账。

## 构建合并

- EN 配置直接写入 `_site/`。
- 每种非 EN 语言构建到 `.jekyll-<lang>/`，再 `rsync` 到 `_site/<lang>/`。
- `scripts/i18n_postprocess.py` 按去掉语言前缀后的 slug 分组，注入 hreflang alternates + x-default，并生成合并 sitemap；幂等。
- `_data/languages.yml` 驱动语言下拉与 `assets/js/i18n.js`，不要把语言写死成中英二元。

## 新语言

只在明确要求时运行 `bash scripts/new-language.sh <code> <label> [short]`。之后必须逐项复核：

- glossary 的 sed 替换是否遗漏；
- `feed.path` 是否有前导 `/`；
- glossary/exclude/404 是否补齐；
- `i18n.js` 是否残留二语回退；
- 页脚是否残留从 zh 复制的文案；
- 完整构建 + D03/D05/D06。

不得改英文默认 URL，不得无 301 改已发布 permalink。

## 发布边界

- 新文先写 `seo/drafts/`，确认后再移入正式目录。
- 一次只推进一个任务，完成后停下让用户检查。
- GSC 请求索引由用户手动提交；CI 的 IndexNow 已覆盖首页/Glossary，不重复手动。
- 不新建 llms.txt；不修改 `_site/`；不提交缩略图、`seo/data/`、GSC 凭据、`.pagefind-bin/`、`.jekyll-*`。
