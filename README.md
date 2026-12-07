# Repro: unittest subTest tests left out of "Run All Tests"

For <https://github.com/microsoft/vscode-python/issues/26337>

10 unittest tests, no dependencies:

| File | Tests | Use `subTest` |
| --- | --- | --- |
| `tests/unit/test_plain.py` | 3 | none |
| `tests/unit/test_mixed.py` | 4 | 2 |
| `tests/unit/test_all_subtests.py` | 3 | all 3 |

Every "Run All Tests" should send all 10 test ids. With the bug, a run sends
only the 5 tests that don't use `subTest`, and `test_all_subtests.py` drops out
completely.

## Steps

1. Create a venv with any Python 3.10+ (`python -m venv .venv`), open this
   folder on its own in VS Code (File > Open Folder, not added to a
   multi-root workspace) and select the `.venv` interpreter.
2. Testing panel: Refresh Tests, then Run All Tests.
3. Without refreshing, Run All Tests again. Repeat a few times, with and
   without refreshing in between.
4. Count the test ids sent in each run (command below).

## Counting the test ids per run

Each run logs `Running UNITTEST execution for the following test ids: ...` in
the Python output channel. This prints the count for every run of this
project in today's VS Code logs (PowerShell):

```powershell
Get-ChildItem "$env:APPDATA\Code\logs\$(Get-Date -Format yyyyMMdd)*" -Directory |
  Get-ChildItem -Recurse -Filter Python.log | Where-Object { $_.FullName -like '*ms-python.python*' } |
  ForEach-Object { Get-Content $_.FullName } |
  Where-Object { $_ -like '*Running UNITTEST execution*' -and $_ -like '*tests.unit.test_plain*' } | Sort-Object |
  ForEach-Object { $ids = ($_ -split 'test ids: ')[1].Trim() -split ','; "{0}  ids={1}  subtest-file={2}" -f $_.Substring(0, 23), $ids.Count, ($ids | Where-Object { $_ -like '*test_all_subtests*' }).Count }
```

A window's log can sit under an older session folder, so this searches all of
today's. Coverage runs fail with exit code 1 (and show every test as skipped)
unless `coverage` is installed in the venv (`.venv\Scripts\python -m pip install coverage`).

Expected: `ids=10  subtest-file=3` on every run. The bug shows as
`ids=5  subtest-file=0`.

## Command-line check

All 10 tests run outside VS Code:

```text
.venv\Scripts\python -m unittest discover -v -s ./tests -p "test_*.py"
```
