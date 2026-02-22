"""
AI Employee - Main Controller
Unified entry point for all AI Employee operations.
"""

import os
import sys
from pathlib import Path
from datetime import datetime

from inbox_processor import InboxProcessor


class AIEmployee:
    """Main AI Employee controller."""

    def __init__(self):
        self.processor = InboxProcessor()
        self.base_path = Path(".")

    def print_status(self):
        """Print current system status."""
        print("\n" + "=" * 50)
        print("       AI EMPLOYEE SYSTEM - STATUS")
        print("=" * 50)

        folders = {
            "Inbox": "Inbox",
            "Needs_Action": "Needs_Action",
            "Done": "Done",
            "Logs": "Logs",
            "Skills": "Skills"
        }

        print("\n[Folder Status]")
        for name, path in folders.items():
            count = len(list(self.base_path.glob(f"{path}/*.md"))) if self.base_path.glob(f"{path}/*.md") else 0
            print(f"   {name}: {count} files")

        print("\n[Available Skills]")
        skills = list(self.base_path.glob("Skills/*.md"))
        for skill in skills:
            print(f"   - {skill.stem}")

        print("=" * 50 + "\n")

    def process_inbox(self):
        """Process all files in Inbox."""
        inbox = self.base_path / "Inbox"
        if not inbox.exists():
            print("[ERROR] Inbox folder not found!")
            return

        files = list(inbox.glob("*.md"))
        if not files:
            print("[INFO] Inbox is empty. No files to process.")
            return

        print(f"[INFO] Found {len(files)} file(s) in Inbox\n")

        for file_path in files:
            print(f"Processing: {file_path.name}")
            result = self.processor.process_file(file_path)

            if result['success']:
                print(f"  [OK] Moved to {result['destination']}/")
                if result['summary']:
                    summary = result['summary'][:80] + "..." if len(result['summary']) > 80 else result['summary']
                    print(f"  [Summary] {summary}")
            else:
                print(f"  [ERROR] {result.get('error', 'Unknown error')}")
            print()

    def show_dashboard(self):
        """Display Dashboard.md content."""
        dashboard = self.base_path / "Dashboard.md"
        if dashboard.exists():
            print("\n" + "=" * 50)
            print("       DASHBOARD")
            print("=" * 50 + "\n")
            content = dashboard.read_text(encoding='utf-8')
            # Replace emojis for console compatibility
            content = content.replace('✅', '[OK]').replace('→', '->')
            print(content)
        else:
            print("[ERROR] Dashboard.md not found!")

    def show_logs(self, days=1):
        """Show recent logs."""
        logs_folder = self.base_path / "Logs"
        if not logs_folder.exists():
            print("[ERROR] Logs folder not found!")
            return

        log_files = sorted(logs_folder.glob("*.log"), reverse=True)[:days]

        print("\n" + "=" * 50)
        print(f"       RECENT LOGS (Last {days} day(s))")
        print("=" * 50 + "\n")

        for log_file in log_files:
            print(f"[LOG] {log_file.name}")
            print("-" * 40)
            print(log_file.read_text(encoding='utf-8'))
            print()
    
    def run_watcher(self, interval=5):
        """Run the file watcher."""
        import time
        from watcher import InboxWatcher
        
        watcher = InboxWatcher()
        watcher.run()
    
    def interactive_menu(self):
        """Show interactive menu."""
        while True:
            print("\n" + "=" * 50)
            print("       AI EMPLOYEE - MAIN MENU")
            print("=" * 50)
            print("1. Process Inbox")
            print("2. Show Status")
            print("3. Show Dashboard")
            print("4. Show Logs")
            print("5. Start Watcher (continuous)")
            print("6. Exit")
            print("=" * 50)
            
            choice = input("\nEnter choice (1-6): ").strip()
            
            if choice == "1":
                self.process_inbox()
            elif choice == "2":
                self.print_status()
            elif choice == "3":
                self.show_dashboard()
            elif choice == "4":
                self.show_logs()
            elif choice == "5":
                self.run_watcher()
            elif choice == "6":
                print("\nGoodbye!")
                break
            else:
                print("[ERROR] Invalid choice. Please try again.")


def main():
    """Main entry point."""
    employee = AIEmployee()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "process":
            employee.process_inbox()
        elif command == "status":
            employee.print_status()
        elif command == "dashboard":
            employee.show_dashboard()
        elif command == "logs":
            days = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            employee.show_logs(days)
        elif command == "watch":
            employee.run_watcher()
        elif command == "menu":
            employee.interactive_menu()
        else:
            print(f"Unknown command: {command}")
            print("Available commands: process, status, dashboard, logs, watch, menu")
    else:
        # Default: show menu
        employee.interactive_menu()


if __name__ == "__main__":
    main()
