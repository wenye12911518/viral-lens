---
name: viral-lens
description: 用本地视频统计 CSV 或 JSON 找出相对历史异常的作品，制作可交给 Scene Reel 的匿名数据卡。
---
定位项目根目录的 lens.py，确认输入已授权，检查平台、类型和观察小时是否可比。使用新输出目录执行 python lens.py 输入文件 输出目录。
读取 metrics.json，按行号解释中位数、样本量和千播收藏。区分待复核和异常增长，避免根据相关性断言原因。
有 story.json 且用户需要视频时，按 WORKFLOW.md 交给 Scene Reel。没有时说明缺失条件。不要自动抓取或发布。
