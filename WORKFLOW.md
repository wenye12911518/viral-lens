# 联动实战 · 从数据筛选到成片复盘

把两个项目解压到同一个父目录，保留 viral-lens 和 scene-reel 目录名。进入父目录执行下列命令。需要 Python 3.12、Pillow 和支持 libx264 的 FFmpeg。示例使用 Windows 系统字体，其他平台请填入有权使用的中文字体文件路径。每次使用新的输出目录。

~~~powershell
python -m pip install -r scene-reel/requirements.txt
python viral-lens/lens.py viral-lens/demo.csv run01/analysis
python scene-reel/reel.py run01/analysis/story.json run01/vertical --font msyh.ttc
python scene-reel/reel.py run01/analysis/story.json run01/horizontal --font msyh.ttc --wide
~~~

## 为什么配合使用

单看播放量会把账号规模和视频本身的表现混在一起。先找出同一账号、平台、类型、观察时长下表现突出的内容，再把核实过的指标转入分镜，能少抄一次数字。账号、链接和原始标题不会传给渲染器。仅有数据卡时适合内部复盘，面向观众的作品还需要原创观点和演示。

1. 打开 run01/analysis/index.html。模拟数据第 6 条播放 820 次，前五条为 100、110、90、100、4000，中位数 100。即使其中有一次高峰，仍能看出本条达到平时的 8.2 倍。41 次收藏除以 820 次播放得到 5%，即每千次播放 50 次收藏。两种单位不能混用。
2. 核对 metrics.json 和 story.json。最多取倍数最高的五个异常增长记录，再跳过缺收藏数的记录。无合适数据时不会输出 story.json。此时先检查 age_hours 和历史样本，或用 scene-reel/demo.json 独立试片。不要为凑数伪造数据。
3. 查看生成的 preview.png，再检查 film.mp4、film.srt 的字幕与读数。默认竖版适合手机，横版适合汇报。若需要配音，附加 --wav narration.wav。分镜文件保留在本地。
4. 将复盘用于下一条原创片。比如做两条同主题视频，A 版开头先展示结果，B 版先讲操作步骤，尽量保持其余内容、发布时间段和时长相近。把两条都在发布满 24 小时的统计写回 CSV，使用不同 id，并统一填 age_hours=24。再次运行到 run02/analysis，比较倍数和千播收藏。单轮差异不足以证明因果，也不能保证流量提升。

## 给 AI 的联动指令

> 先读本地 metrics.json，选出同观察小时、历史充足的异常记录。解释基线、倍数和收藏率，列出无法判断的原因。仅依据我提供的原创素材提出两种开头，保留原始数值和单位。按 scene-reel/demo.json 的格式输出数据卡分镜，每个百分比都要能追溯到分子和分母。没有依据时不要编数字。生成预览和 SRT，核对后给出下轮对照实验方案。不要联网、上传或发布。

分享前单独复核业务数字、旁白和字幕。即便去掉了账号，业务数据也可能敏感。
