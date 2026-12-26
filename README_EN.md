# viral-lens

[![Tests](https://github.com/wenye12911518/viral-lens/actions/workflows/tests.yml/badge.svg)](https://github.com/wenye12911518/viral-lens/actions/workflows/tests.yml) · [中文](README.md)

[Codex Practical Skills](https://github.com/wenye12911518/codex-practical-skills) packaged this project for a [release check](https://github.com/wenye12911518/codex-practical-skills/blob/main/CASE_STUDY.md) covering extraction, unit tests and a four-second render.

Compare video metrics within platform, author, content type and observation age.

CSV or JSON → validation → cohort statistics → HTML and optional storyboard

## Local setup

Extract the archive, enter the project folder and use an isolated Python environment. Python 3.12 standard library only. Supply a CSV with unique headers, a JSON array or an object with a posts array. Required fields are id, author, created_at with timezone and integer views. Supply platform, content_type, age_hours and bookmarks for useful comparisons. Use a fresh output folder. Open report/index.html. The demo yields 8.2 times the median and a 5% save rate. With fewer than five prior observations no anomaly is declared. Unknown age or fewer than 500 views requires review. Only qualifying records with save data generate story.json.

~~~sh
python lens.py demo.csv report
python -B -m unittest
~~~

No account, service, API key or cloud assistant is required for the CLI. Optional Python settings in .env.example must be set in the shell. The application does not load dotenv files. Keep private data outside the repository. Counts and row numbers may identify private activity. Keep inputs and reports local.

## Render your analysis with Scene Reel

[Scene Reel](https://github.com/wenye12911518/scene-reel) turns the exported `story.json` into a video. Review `run01/analysis/index.html` before rendering to check the figures.

Place `viral-lens` and `scene-reel` side by side. **Run from their parent directory** with Python 3.12 and FFmpeg with libx264 on PATH. Replace the Windows font name `msyh.ttc` with a licensed font supporting Chinese if needed. Replace every occurrence of `run01` with a fresh directory name on repeat runs.

~~~sh
python -m pip install -r scene-reel/requirements.txt
python viral-lens/lens.py viral-lens/demo.csv run01/analysis
python scene-reel/reel.py run01/analysis/story.json run01/vertical --font msyh.ttc
python scene-reel/reel.py run01/analysis/story.json run01/horizontal --font msyh.ttc --wide
~~~

Demo row 6 has **8.2×** the historical median views and a **5%** save rate (41 of 820). Each of `run01/vertical` and `run01/horizontal` contains a four-second `film.mp4`, subtitles (`film.srt`) and a preview (`preview.png`).

No `story.json` with your own data? Check for at least five earlier records in the same group, known observation hours and a save count on a shortlisted spike. To test rendering independently, use `scene-reel/demo.json`. [Extended workflow in Chinese](WORKFLOW.md)

Original work is under the [MIT License](LICENSE). See [credits](NOTICE.md), [security](SECURITY.md) and [Chinese documentation](README.md).

## Release and demo · v1.0.1

Follow seven sample rows through an HTML report and a JSON storyboard.

[Downloads and checksums](https://github.com/wenye12911518/viral-lens/releases/tag/v1.0.1) · [MP4](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/demo.mp4) · [PNG](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/preview.png)

![Follow seven sample rows through an HTML report and a JSON storyboard.](https://github.com/wenye12911518/viral-lens/releases/download/v1.0.1/preview.png)

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)
