# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/aizen99829/entry-the-comment-above-the-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/aizen99829/entry-the-comment-above-the-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)

One line of comment, written above fragile production code — the
kind of warning every engineer has seen, ignored, and regretted.

> # Nobody knows why this works, and whoever wrote it quit - touch it and the 3am pager learns your name.

It works because nobody dares to find out why it works. The author
is gone, the tests are green for reasons unrelated to this code, and
the pager has an excellent memory for names.

## How it runs

`main.py` writes the single final comment line to `/output/entry.txt`
and prints it with its character count. It validates the line first:
exactly one line, at most 150 characters, no wrapping.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
