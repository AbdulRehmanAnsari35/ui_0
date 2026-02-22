"""
AI Employee - Live Demo
Shows step-by-step processing with visual output.
"""

import os
import time
from pathlib import Path
from datetime import datetime

# Clear screen
os.system('cls' if os.name == 'nt' else 'clear')

print("""
+==============================================================+
|           AI EMPLOYEE SYSTEM - LIVE DEMONSTRATION            |
+==============================================================+
""")

from inbox_processor import InboxProcessor

processor = InboxProcessor()

print("\n[1] INITIAL STATUS")
print("=" * 60)

folders = ['Inbox', 'Needs_Action', 'Done', 'Logs', 'Skills']
for folder in folders:
    path = Path(folder)
    count = len(list(path.glob('*.md'))) if path.exists() else 0
    print(f"   {folder:20} : {count} files")

# Create a new demo task
print("\n\n[2] CREATING NEW TASK IN INBOX...")
print("=" * 60)

demo_task = '''# Social Media Strategy - March 2026

## Objective

Increase social media engagement by 40% in Q1 2026.

## Platforms

- Instagram (Primary focus)
- LinkedIn (B2B content)
- Twitter/X (Customer support)
- TikTok (New initiative)

## Content Calendar

### Week 1: Product Launch Teasers
- Behind-the-scenes content
- Product sneak peeks
- Team introductions

### Week 2: Launch Week
- Live product demo
- Influencer collaborations
- User-generated content campaign

### Week 3: Customer Stories
- Testimonials
- Case studies
- Success metrics

### Week 4: Community Engagement
- Q&A sessions
- Polls and surveys
- Giveaways

## Action Items

- Need to hire social media manager
- Schedule content creation meetings every Monday
- Coordinate with design team for graphics
- Set up analytics tracking
- Prepare budget proposal for paid ads

## Budget

- Organic content: $2,000/month
- Paid advertising: $5,000/month
- Influencer partnerships: $3,000/month

## KPIs to Track

- Follower growth rate
- Engagement rate (likes, comments, shares)
- Click-through rate
- Conversion rate
- Reach and impressions

## Deadline

Campaign starts: March 10th, 2026
First report due: March 31st, 2026

---

*Strategy document prepared by Marketing Team*
'''

task_file = Path('Inbox/07_Social_Media_Strategy.md')
with open(task_file, 'w', encoding='utf-8') as f:
    f.write(demo_task)

print(f"   [OK] Created: {task_file.name}")
print(f"   [OK] Location: Inbox/")
print(f"   [OK] Content: {len(demo_task)} characters")

time.sleep(1)

print("\n\n[3] READING AND ANALYZING CONTENT...")
print("=" * 60)

content = processor.read_file(task_file)
print(f"   [OK] File read successfully")
print(f"   [OK] Content length: {len(content)} characters")
print(f"   [OK] Lines: {len(content.split(chr(10)))}")

time.sleep(1)

print("\n\n[4] GENERATING SUMMARY...")
print("=" * 60)

summary = processor.summarize_content(content)
print(f"   [OK] Summary:")
print(f"       \"{summary}\"")

time.sleep(1)

print("\n\n[5] DETECTING ACTION ITEMS...")
print("=" * 60)

action_items = processor.extract_action_items(content)
print(f"   [OK] Found {len(action_items)} action items:")
for item in action_items[:5]:
    short = item[:60] + '...' if len(item) > 60 else item
    print(f"       - {short}")

time.sleep(1)

print("\n\n[6] DETERMINING TASK TYPE...")
print("=" * 60)

is_actionable = processor.is_actionable(content)
is_done = processor.is_done(content)

print(f"   [OK] Is Actionable? {is_actionable}")
print(f"   [OK] Is Done? {is_done}")
print(f"   [OK] Decision: Move to Needs_Action/")

time.sleep(1)

print("\n\n[7] ADDING TODO LIST...")
print("=" * 60)

new_content = processor.add_todo_list(content, action_items)
print(f"   [OK] TODO list appended")
print(f"   [OK] New content length: {len(new_content)} characters")

time.sleep(1)

print("\n\n[8] MOVING FILE TO NEEDS_ACTION/...")
print("=" * 60)

# Write to destination
dest_path = Path('Needs_Action') / task_file.name
with open(dest_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

# Remove original
task_file.unlink()

print(f"   [OK] File moved: Inbox/ -> Needs_Action/")
print(f"   [OK] New location: {dest_path}")

time.sleep(1)

print("\n\n[9] UPDATING DASHBOARD...")
print("=" * 60)

processor.update_dashboard(task_file.name, summary, 'Needs_Action')
print(f"   [OK] Dashboard.md updated")
print(f"   [OK] Log entry added under 'Latest Activity'")

time.sleep(1)

print("\n\n[10] FINAL STATUS")
print("=" * 60)

for folder in folders:
    path = Path(folder)
    count = len(list(path.glob('*.md'))) if path.exists() else 0
    print(f"   {folder:20} : {count} files")

print("\n\n+==============================================================+")
print("              PROCESSING COMPLETE!")
print("+==============================================================+")

# Show the processed file
print("\n\n[PREVIEW] TODO LIST ADDED TO FILE:")
print("=" * 60)

with open(dest_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    print("".join(lines[-15:]))  # Show last 15 lines (TODO section)

print("\n\n+==============================================================+")
print("              DEMO COMPLETED SUCCESSFULLY!")
print("+==============================================================+")
print("""
KEY FEATURES DEMONSTRATED:
  [OK] File detection in Inbox
  [OK] Content reading and parsing
  [OK] AI-powered summarization
  [OK] Action item extraction
  [OK] Task classification (Actionable vs Done)
  [OK] TODO list generation
  [OK] File movement between folders
  [OK] Dashboard logging

COMMANDS:
  python main.py menu  - Interactive mode
  python ui.py         - Web interface
  python watcher.py    - Continuous monitoring
""")
