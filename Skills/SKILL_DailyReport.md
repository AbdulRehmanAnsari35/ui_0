# Skill: Generate Daily Report

## Description:
Generates a daily summary report of all processed files, statistics, and activity from the AI Employee system.

## Trigger phrases:
- "generate daily report"
- "show me today's summary"
- "what was done today"
- "daily status report"
- "activity report"

## Steps:
1. Scan the `Done/` folder for files processed today (match completion date).
2. Scan the `Needs_Action/` folder for pending items.
3. Read `Dashboard.md` to get activity logs from today.
4. Count files in each folder for statistics.
5. Generate a summary report including:
   - Total files processed today
   - List of completed tasks with brief descriptions
   - Pending items requiring attention
   - Key metrics (processing time, success rate)
6. Create a new report file in `Logs/` folder with format `YYYY-MM-DD_daily_report.md`.
7. Update `Dashboard.md` with a link to the new report.
8. Output the report summary to console.
