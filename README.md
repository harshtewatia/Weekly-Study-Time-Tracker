# Weekly Study Time Tracker

A menu-driven Python capstone project for tracking and analysing study sessions over one week.

## Program plan
Each session contains day (1–7, Monday–Sunday), subject and positive whole minutes. A `StudySession` object saves a record in `study_log.csv`. A loop and functions implement the five menu choices. Pandas reads and groups the CSV, NumPy calculates statistics, and Matplotlib produces the charts.

## Setup and run
Install Python 3, then open a terminal in this folder.

```bash
python -m pip install -r requirements.txt
python study_tracker.py
```
On systems where Python is called `python3`, replace `python` with `python3` in both commands.

## Menu
1. Add a session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit

## Files
- `study_tracker.py` — complete runnable program
- `study_log.csv` — 10 sample sessions covering three subjects and five days
- `subject_chart.png` — bar chart
- `daily_chart.png` — line chart in day order
- `requirements.txt` — dependencies
- `sample_output.txt` — actual menu, saved records and summary output
- `test_results.txt` — actual test results

## Sample analysis
- Total: 455 minutes
- Average: 45.50 minutes per session
- Longest: 75 minutes

## Charts
![Minutes by subject](subject_chart.png)

![Minutes by day](daily_chart.png)

## Testing
| Test | Input | Result |
|---|---|---|
| Valid entry | 1, Python, 45 | PASS — saved and visible after restart |
| Invalid minutes | 2, Python, -10 | PASS — error displayed; CSV unchanged |
| Missing CSV | View sessions without CSV | PASS — clear message and menu continues |

Tests were executed on a temporary copy so the original ten sample sessions remain unchanged. The charts were generated using Matplotlib's non-interactive backend; running option 4 in a desktop Python environment also opens the chart windows.

## Observations
1. Python has the highest total study time (215 minutes), while Mathematics has the lowest (105 minutes).
2. Friday has the highest daily total (125 minutes), and Thursday has the lowest recorded daily total (70 minutes).
