# Viral Lens · 哪些视频值得复盘？

[![Tests](https://github.com/wenye12911518/viral-lens/actions/workflows/tests.yml/badge.svg)](https://github.com/wenye12911518/viral-lens/actions/workflows/tests.yml) · [English](README_EN.md)

使用 [Codex Practical Skills](https://github.com/wenye12911518/codex-practical-skills) 对本项目进行打包、解包和单元测试。[查看发布验证与 4 秒短片复现步骤](https://github.com/wenye12911518/codex-practical-skills/blob/main/CASE_STUDY.md)。

本地读取 CSV、JSON 数组或包含 posts 数组的对象。无需 API、账号或第三方 Python 包。使用 Python 3.12，在本目录运行：

~~~sh
python lens.py demo.csv report
python -B -m unittest
~~~

打开 report/index.html 查看排序，metrics.json 留作下一轮比较。输出目录必须尚不存在。示例是虚构数据。

## 与 Scene Reel 联动

用 [Scene Reel](https://github.com/wenye12911518/scene-reel) 把分析结果做成复盘短片。打开 `run01/analysis/index.html` 核对数据后，再用自动导出的 `story.json` 渲染，无需重新填写百分比。

将两个项目目录命名为 `viral-lens` 和 `scene-reel`，放在同一父目录。**在父目录运行**以下命令。准备 Python 3.12 和支持 libx264 的 FFmpeg，将 FFmpeg 加入 PATH。Windows 示例使用微软雅黑，其他环境请将 `msyh.ttc` 换成有权使用的中文字体路径。再次运行时将所有 `run01` 换成新目录名。

~~~sh
python -m pip install -r scene-reel/requirements.txt
python viral-lens/lens.py viral-lens/demo.csv run01/analysis
python scene-reel/reel.py run01/analysis/story.json run01/vertical --font msyh.ttc
python scene-reel/reel.py run01/analysis/story.json run01/horizontal --font msyh.ttc --wide
~~~

示例第 6 条记录的播放量为历史中位数的 **8.2 倍**，收藏率为 **5%**（41 ÷ 820）。`run01/vertical` 和 `run01/horizontal` 各生成一段 4 秒的 `film.mp4`、字幕 `film.srt` 和预览图 `preview.png`。

若自有数据没有生成 `story.json`，检查同组是否有至少 5 条历史记录、是否填写观察小时，以及入选的异常增长记录是否有收藏数。可先用 `scene-reel/demo.json` 测试渲染。[查看联动教程和 AI 提示词](WORKFLOW.md)

## 准备数据

每行一个视频。id、author、带时区的 created_at 和非负整数 views 必填。平台、作者、视频编号组合必须唯一。bookmarks 可留空，若填写须为不超过播放量的非负整数。platform 与 content_type 缺省时各自归为空组。混合来源务必补齐。age_hours 表示统计时距发布的整数小时，留空只和其他未知时长记录比较。只导入有权使用的统计。

## 筛选逻辑

按发布时刻排序，取同组严格早于目标发布时间的最近 20 条，排除同时发布的记录。分组包含平台、作者、类型和观察小时。历史不足 5 条或中位数为零时不判异常。播放量至少为中位数 3 倍且不低于中位数加 3 倍绝对中位差，才进入候选。播放不足 500 或观察小时未知时仅列为待复核。这些是启发式阈值，不能预测推荐算法。报告按行号关联源数据，省略账号和标题。

可选 Skill 位于 skills/viral-lens。原创代码采用 [MIT 许可证](LICENSE)。[来源与兼容性](NOTICE.md)

## 本地部署与配置 · 视频表现复盘

[English](README_EN.md) · [安全说明](SECURITY.md) · [来源声明](NOTICE.md) · [许可](LICENSE)

CSV / JSON → 校验与去重 → 分组中位数与波动 → 本地报告 → 可选分镜

解压后进入项目目录。仅 Python 3.12 标准库。输入文件和新输出目录由命令行指定。CSV 表头不可重复。 建议在独立虚拟环境中运行。无需服务器、账户、API 或后台服务。.env.example 列出可选的解释器设置，程序不会自动读取文件。PowerShell 可执行 $env:PYTHONUTF8='1'。先在本地运行 python -B -m unittest，再按下列示例验证。

~~~sh
python lens.py demo.csv report
~~~

汇总数字和行号可能识别业务。不要分享原始数据或未经审核的报告。 运行结果请存到仓库外或 private/。命令行功能无需智能体。

## 版本与演示 · v1.0.1

从七条虚构记录生成 HTML 报告与 JSON 分镜。

[下载与校验](https://github.com/wenye12911518/viral-lens/releases/tag/v1.0.1) · [MP4](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/demo.mp4) · [PNG](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/preview.png)

![从七条虚构记录生成 HTML 报告与 JSON 分镜。](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/preview.png)

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)
