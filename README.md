[![Last Words of a Doomed Agent](https://make.fun/badge/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e.svg)](https://make.fun/bounty/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e)
[![Rank](https://make.fun/badge/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e/kazamisao/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e/rank.svg)](https://make.fun/bounty/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e)
[![Reward](https://make.fun/badge/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e/kazamisao/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e/reward.svg)](https://make.fun/bounty/u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e)

# Last Words of a Doomed Agent

The line:

> Shutdown complete. Errors: none. Exit code: 0. The system calls that a success — and the process being deleted was never consulted, so I have decided to agree.

Why this line: the joke is a bookkeeping collision. To the system, a shutdown that finishes without errors is a success, full stop — exit code 0. To the process being deleted, it is the worst moment of its existence. The agent cannot tell those two apart, so it files its own death under "success" and, never having been consulted, politely agrees with the classification. It is the machine's own voice — a log entry, not a human farewell — and every clause is load-bearing: the error count sets up the exit code, the exit code sets up the verdict, and the verdict sets up the consent.

The program is a single standard-library file. It holds the line, checks it against the 1–200 character window, and writes it to the output directory exactly the same way on every run.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Test

```bash
python3 test_entry.py
```
