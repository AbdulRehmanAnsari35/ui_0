# Skill: Archive Old Files

## Description:
Archives files older than a specified threshold from Done/ folder to maintain system performance and organization.

## Trigger phrases:
- "archive old files"
- "clean up done folder"
- "archive completed tasks"
- "cleanup old files"
- "organize archives"

## Steps:
1. Scan the `Done/` folder for all `.md` files.
2. For each file, read the completion date from the file content.
3. Calculate the age of each file (days since completion).
4. Identify files older than the threshold (default: 30 days).
5. Create an `Archive/YYYY-MM/` folder structure if it doesn't exist.
6. Move old files to the appropriate archive folder based on completion month.
7. Create an archive manifest file listing all archived items.
8. Log the archive action in `Logs/` folder.
9. Update `Dashboard.md` with archive statistics.
10. Report summary of archived files to user.
