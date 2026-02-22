# Skill: Triage Inbox

## Description:
Scans the Inbox/ folder for .md files, summarizes each file's content, determines if it's actionable or done, moves files to the appropriate folder (Needs_Action/ or Done/), and logs all activity to Dashboard.md.

## Trigger phrases:
- "process inbox"
- "triage inbox"
- "scan inbox"
- "organize my notes"
- "process my markdown files"

## Steps:
1. Scan the `Inbox/` folder for all `.md` files.
2. For each `.md` file found:
   a. Read the file content.
   b. Generate a 1-2 sentence summary of the content.
   c. Determine if the content is **actionable** (requires follow-up tasks) or **done** (completed/completed items).
3. If **actionable**:
   a. Move the file to `Needs_Action/` folder.
   b. Append a TODO list at the end of the file based on identified action items.
4. If **done**:
   a. Move the file to `Done/` folder.
   b. Add a completion date at the end of the file (e.g., `**Completed:** YYYY-MM-DD`).
5. Append a log entry to `Dashboard.md` under the `## Latest Activity` section in the format:
   ```
   - Processed [file name]: [summary] - Moved to [folder]
   ```
6. Repeat until all `.md` files in `Inbox/` have been processed.
