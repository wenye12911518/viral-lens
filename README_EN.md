# viral-lens

Compare video metrics within platform, author, content type and observation age.

CSV or JSON → validation → cohort statistics → HTML and optional storyboard

## Local setup

Extract the archive, enter the project folder and use an isolated Python environment. Python 3.12 standard library only. Supply a CSV with unique headers, a JSON array or an object with a posts array. Required fields are id, author, created_at with timezone and integer views. Supply platform, content_type, age_hours and bookmarks for useful comparisons. Use a fresh output folder. Open report/index.html. The demo yields 8.2 times the median and a 5% save rate. With fewer than five prior observations no anomaly is declared. Unknown age or fewer than 500 views requires review. Only qualifying records with save data generate story.json. Pass that file to Scene Reel as its input. [Worked example in Chinese](WORKFLOW.md).

~~~sh
python lens.py demo.csv report
python -B -m unittest
~~~

No account, service, API key or cloud assistant is required for the CLI. Optional Python settings in .env.example must be set in the shell. The application does not load dotenv files. Keep private data outside the repository. Counts and row numbers may identify private activity. Keep inputs and reports local.

Original work is under [MIT + NO CLAUDE](LICENSE), which restricts eligible users. See [credits](NOTICE.md), [security](SECURITY.md) and [Chinese documentation](README.md).
