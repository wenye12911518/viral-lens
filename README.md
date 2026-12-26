# Viral Lens · 哪些视频值得复盘？

本地读取 CSV、JSON 数组或包含 posts 数组的对象。无需 API、账号或第三方 Python 包。使用 Python 3.12，在本目录运行：

~~~sh
python lens.py demo.csv report
python -B -m unittest
~~~

打开 report/index.html 查看排序，metrics.json 留作下一轮比较。输出目录必须尚不存在。示例是虚构数据。

**配合 Scene Reel 使用**　将 report/story.json 转成竖屏数据短片或横屏复盘卡，避免手动录入百分比。[联动教程、实测样例与 AI 提示词](WORKFLOW.md)

## 准备数据

每行一个视频。id、author、带时区的 created_at 和非负整数 views 必填。平台、作者、视频编号组合必须唯一。bookmarks 可留空，若填写须为不超过播放量的非负整数。platform 与 content_type 缺省时各自归为空组。混合来源务必补齐。age_hours 表示统计时距发布的整数小时，留空只和其他未知时长记录比较。只导入有权使用的统计。

## 筛选逻辑

按发布时刻排序，取同组严格早于目标发布时间的最近 20 条，排除同时发布的记录。分组包含平台、作者、类型和观察小时。历史不足 5 条或中位数为零时不判异常。播放量至少为中位数 3 倍且不低于中位数加 3 倍绝对中位差，才进入候选。播放不足 500 或观察小时未知时仅列为待复核。这些是启发式阈值，不能预测推荐算法。报告按行号关联源数据，省略账号和标题。

可选 Skill 位于 skills/viral-lens。原创代码采用 [MITNC-1.0](LICENSE)，含使用主体限制。[来源与兼容性](NOTICE.md)

## 本地部署与配置 · 视频表现复盘

[English](README_EN.md) · [安全说明](SECURITY.md) · [来源声明](NOTICE.md) · [许可](LICENSE)

CSV / JSON → 校验与去重 → 分组中位数与波动 → 本地报告 → 可选分镜

解压后进入项目目录。仅 Python 3.12 标准库。输入文件和新输出目录由命令行指定。CSV 表头不可重复。 建议在独立虚拟环境中运行。无需服务器、账户、API 或后台服务。.env.example 列出可选的解释器设置，程序不会自动读取文件。PowerShell 可执行 $env:PYTHONUTF8='1'。先在本地运行 python -B -m unittest，再按下列示例验证。

~~~sh
python lens.py demo.csv report
~~~

汇总数字和行号可能识别业务。不要分享原始数据或未经审核的报告。 运行结果请存到仓库外或 private/。命令行功能无需智能体。MITNC-1.0 对使用主体有限制，见 [协议来源](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
