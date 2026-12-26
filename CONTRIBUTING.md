# Contributing to Viral Lens / 贡献指南

Search [Issues](https://github.com/wenye12911518/viral-lens/issues) before opening a report. Include expected median, observation window and a fictional CSV row. Use synthetic data only. See [SECURITY.md](SECURITY.md) for sensitive reports.

反馈前先搜索已有问题。请提供预期中位数、观察窗口与虚构的 CSV 记录。只用虚构数据，敏感问题参阅安全说明。

## Local checks / 本地验证

Use an isolated Python 3.12 environment in the project root. 
在仓库根目录运行，重复试验时用新的输出目录。

~~~sh
python -B -m unittest -v
python -B lens.py demo.csv report
~~~

Follow seven sample rows through an HTML report and a JSON storyboard. 从七条虚构记录生成 HTML 报告与 JSON 分镜。

Fork the project and work on a topic branch. Add a regression test for changed behavior. Submit one focused pull request with commands, expected output and actual results. Update both READMEs for user-visible changes. Keep local reports and generated media out of commits.

从个人分支发起单一主题的 PR。行为改变需补回归测试，列出命令和实际结果，用户可见变化请同步中英文说明。不要提交本地报告和生成文件。
