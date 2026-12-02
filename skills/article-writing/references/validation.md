# 校验、构建与收尾

## 文章级自检

写完后先运行：

```bash
python3 skills/article-writing/scripts/check_article.py <draft-or-post.md>
```

脚本检查：front matter 必填字段、title/description 长度、裸 `&`、tags 产品白名单、封面 slug、中文多余空格、AI 套话、非 EN 内链前缀、重复标题、FAQ 问句形态，以及 `_posts/**` 的跨语言词义对照/翻译解释段。FAIL 必须清零；WARN 需要逐条判断并在汇报中说明。

## 构建

```bash
# 日常快速预览；D12 搜索索引会假阳性 FAIL
SKIP_PAGEFIND=1 bash scripts/build.sh

# 发布前 / CI 同款完整构建
JEKYLL_ENV=production bash scripts/build.sh
```

任何源文件改动（文章、模板、CSS、图片）都必须构建；本地预览服务器只读 `_site/`，构建后硬刷新。

## 验收

```bash
python3 scripts/site_audit.py
python3 scripts/perf_budget.py
bundle exec htmlproofer _site --disable-external --ignore-urls "/^http:\/\/127.0.0.1/,/^http:\/\/0.0.0.0/,/^http:\/\/localhost/"
npm run test:visual
```

验收目标：`{PASS:N, FAIL:0, WARN:0}`，`BASE` 为空。不要使用过时的“从 SITE-AUDIT.md 抽内嵌脚本”口径；单一权威脚本是 `scripts/site_audit.py`。

## 常见失败

| 现象 | 处理 |
|---|---|
| D12 FAIL 但用了 `SKIP_PAGEFIND=1` | 快速预览的正常假阳性，最终验收必须完整构建 |
| D17/D18 FAIL | 非 EN 骨架/目录/图片行序未跟随 EN，以 EN 为准补齐 |
| D19 FAIL | 缺规范产品标签或标签变体，改用白名单英文品牌名 |
| D08 / 图片 404 | 封面 slug 与文章名不一致，或原图未提交/未构建 |
| META-04/06 FAIL | description/JSON-LD 有裸 `&`，改成 `and` 或 `&amp;` |
| CONTENT-03 FAIL | 汉字之间用空格分词，删除多余空格 |
| hreflang/canonical 报错 | 不要手改；检查 slug 分组与 `scripts/i18n_postprocess.py` 输入 |

## 收尾台账

- `seo/SEO-KEYWORDS.md`：更新目标词覆盖状态。
- `seo/SEO-I18N-PROGRESS.md`：多语言任务状态。
- `seo/SEO-PROGRESS.md`：优化任务与长期红线；数量以文件系统实测为准。
- `seo/SITE-AUDIT.md` §8：验收结果汇总。

只写长期价值内容；bug 修复、细节/格式调整、一致性修复不同步进 `SEO-OPTIMIZATION-PLAN.md`。

## 发布边界

- 草稿先行，用户确认后才发布到正式目录。
- 一次只做一个任务，完成后停下等待检查。
- GSC 网址检查由用户手动提交，不自动化。
- 已发布 URL/permalink 不轻易改；确需改先建立重定向方案。
- 不更新 `SEO-METRICS.md` 的“预测提升”作为承诺；新鲜度必须伴随真实正文改动。
