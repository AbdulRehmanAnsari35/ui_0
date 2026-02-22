# AI Employee System

An automated task processing and file management system that acts as your AI employee.

## 📁 Project Structure

```
AI_Employee_Project/
├── Inbox/              # Drop new tasks/files here for AI processing
├── Needs_Action/       # Tasks being processed or pending
├── Done/               # Completed tasks archive
├── Logs/               # Action records and history
├── Skills/             # AI skill definitions (markdown)
│   ├── SKILL_TriageInbox.md
│   ├── SKILL_DailyReport.md
│   ├── SKILL_ArchiveFiles.md
│   └── SKILL_SearchRetrieve.md
├── Dashboard.md        # Project overview & status
├── Company_Handbook.md # AI rules & instructions
├── watcher.py          # File monitoring script
├── inbox_processor.py  # File processing logic
└── requirements.txt    # Python dependencies
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Watcher
```bash
python watcher.py
```

The watcher will:
- Monitor `Inbox/` folder for new `.md` files
- Automatically process files every 5 seconds
- Move files to appropriate folders based on content

### 3. Add Tasks
Simply drop `.md` files into the `Inbox/` folder and the AI will:
- Read and summarize the content
- Determine if it's actionable or complete
- Add TODO lists or completion dates
- Move to `Needs_Action/` or `Done/`
- Log activity in `Dashboard.md`

## 📋 Available Skills

| Skill | Description | Trigger Phrases |
|-------|-------------|-----------------|
| **Triage Inbox** | Process inbox files, summarize, and categorize | "process inbox", "triage inbox" |
| **Daily Report** | Generate daily summary of activities | "generate daily report" |
| **Archive Files** | Archive old completed files | "archive old files" |
| **Search & Retrieve** | Search across all folders | "search for", "find file" |

## 🔧 Configuration

Edit these values in `watcher.py`:
```python
CHECK_INTERVAL_SECONDS = 5  # How often to check for new files
```

## 📝 File Format Examples

### Actionable Task (goes to Needs_Action/)
```markdown
# Meeting Notes - Project Alpha

Discussed project timeline and deliverables.
Need to send follow-up email to client.
Task: Review budget proposal by Friday.

## Notes
- Team meeting every Monday
- Deadline: March 15th
```

### Completed Task (goes to Done/)
```markdown
# Project Beta Launch

Project Beta has been successfully launched.
All deliverables completed and shipped.
✅ Deployment done
✅ Testing completed
✅ Documentation submitted
```

## 📊 Dashboard

The `Dashboard.md` file contains:
- System status
- Folder statistics
- Latest activity log
- Skill inventory

## 🛠️ Manual Processing

To process files manually (without watcher):
```bash
python inbox_processor.py
```

## 📜 Rules & Guidelines

See `Company_Handbook.md` for complete AI behavior rules including:
- File management principles
- Task processing guidelines
- Error handling procedures
- Quality standards

## 🔐 Security Notes

- All processing happens locally
- No external API calls by default
- Files stay within project directory
- Logs maintained for audit trail

## 📈 Future Enhancements

- [ ] AI-powered summaries (OpenAI/Claude integration)
- [ ] Email notifications
- [ ] Web dashboard
- [ ] Calendar integration
- [ ] Natural language commands

---

*AI Employee System v1.0.0*
