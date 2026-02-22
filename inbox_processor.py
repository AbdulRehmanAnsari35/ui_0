"""
AI Employee - Inbox Processor
Processes markdown files from Inbox, summarizes content, and moves to appropriate folders.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path
import re


class InboxProcessor:
    """Processes files from Inbox folder according to triage rules."""
    
    def __init__(self):
        self.inbox_path = Path("Inbox")
        self.needs_action_path = Path("Needs_Action")
        self.done_path = Path("Done")
        self.dashboard_path = Path("Dashboard.md")
        
        # Ensure folders exist
        self.needs_action_path.mkdir(exist_ok=True)
        self.done_path.mkdir(exist_ok=True)
    
    def read_file(self, file_path: Path) -> str:
        """Read content of a markdown file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def summarize_content(self, content: str) -> str:
        """
        Generate a 1-2 sentence summary of the content.
        In a real AI implementation, this would use an LLM.
        For now, uses extractive summarization.
        """
        # Remove markdown formatting for analysis
        text = re.sub(r'[#*_`\[\]\(\)]', ' ', content)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        
        # Take first 1-2 meaningful sentences as summary
        if len(sentences) >= 2:
            summary = sentences[0] + '. ' + sentences[1] + '.'
        elif len(sentences) == 1:
            summary = sentences[0] + '.'
        else:
            summary = content[:150] + '...' if len(content) > 150 else content
        
        # Truncate if too long
        if len(summary) > 200:
            summary = summary[:197] + '...'
        
        return summary
    
    def extract_action_items(self, content: str) -> list:
        """
        Extract potential action items from content.
        Looks for keywords indicating tasks/actions.
        """
        action_keywords = [
            r'should\s+\w+',
            r'need\s+to\s+\w+',
            r'have\s+to\s+\w+',
            r'must\s+\w+',
            r'task[:\s]',
            r'action\s*item',
            r'to\s+do[:\s]',
            r'follow\s+up',
            r'next\s+step',
            r'review\s+\w+',
            r'complete\s+\w+',
            r'finish\s+\w+',
            r'send\s+\w+',
            r'call\s+\w+',
            r'email\s+\w+',
            r'meeting\s+with',
            r'deadline[:\s]',
            r'due[:\s]',
        ]
        
        action_items = []
        lines = content.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            for keyword in action_keywords:
                if re.search(keyword, line_lower):
                    # Clean up the line for TODO
                    clean_line = line.strip().strip('-*#')
                    if clean_line and clean_line not in action_items:
                        action_items.append(clean_line)
                    break
        
        return action_items
    
    def is_actionable(self, content: str) -> bool:
        """
        Determine if content requires action.
        Returns True if action items are found.
        """
        action_indicators = [
            'todo', 'to-do', 'to do',
            'action', 'task', 'need',
            'must', 'should', 'have to',
            'pending', 'waiting', 'follow up',
            'incomplete', 'wip', 'in progress',
            'next:', 'next step', 'upcoming',
            'deadline', 'due', 'by eod',
        ]
        
        content_lower = content.lower()
        for indicator in action_indicators:
            if indicator in content_lower:
                return True
        
        # Also check if there are action items
        if self.extract_action_items(content):
            return True
        
        return False
    
    def is_done(self, content: str) -> bool:
        """
        Determine if content represents completed work.
        """
        done_indicators = [
            'completed', 'finished', 'done',
            'accomplished', 'achieved',
            '✓', '✅', '[x]', '[X]',
            'closed', 'resolved',
            'shipped', 'deployed',
            'submitted', 'delivered',
        ]
        
        content_lower = content.lower()
        done_count = sum(1 for indicator in done_indicators if indicator in content_lower)
        
        # If multiple done indicators found, consider it done
        return done_count >= 2
    
    def add_todo_list(self, content: str, action_items: list) -> str:
        """Append a TODO list to the content."""
        todo_section = "\n\n---\n## TODO List\n"
        
        for item in action_items[:10]:  # Limit to 10 items
            todo_section += f"- [ ] {item}\n"
        
        todo_section += f"\n*Added: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n"
        
        return content + todo_section
    
    def add_completion_date(self, content: str) -> str:
        """Append completion date to the content."""
        completion_info = f"\n\n---\n**Completed:** {datetime.now().strftime('%Y-%m-%d')}\n"
        return content + completion_info
    
    def move_file(self, source: Path, destination_folder: Path) -> Path:
        """Move file to destination folder."""
        destination = destination_folder / source.name
        shutil.move(str(source), str(destination))
        return destination
    
    def update_dashboard(self, file_name: str, summary: str, destination: str):
        """Append log entry to Dashboard.md."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"- [{timestamp}] Processed **{file_name}**: {summary} → Moved to `{destination}/`\n"
        
        if self.dashboard_path.exists():
            content = self.dashboard_path.read_text(encoding='utf-8')
            
            # Find ## Latest Activity section and insert after it
            if '## Latest Activity' in content:
                # Insert after the header
                lines = content.split('\n')
                new_lines = []
                inserted = False
                
                for line in lines:
                    new_lines.append(line)
                    if '## Latest Activity' in line and not inserted:
                        new_lines.append(log_entry)
                        inserted = True
                
                content = '\n'.join(new_lines)
            else:
                # Add the section if it doesn't exist
                content += f"\n## Latest Activity\n{log_entry}"
            
            self.dashboard_path.write_text(content, encoding='utf-8')
    
    def process_file(self, file_path: Path) -> dict:
        """
        Process a single file from Inbox.
        Returns dict with success status and details.
        """
        result = {
            'success': False,
            'destination': None,
            'error': None,
            'summary': None
        }
        
        try:
            # Read file content
            content = self.read_file(file_path)
            
            # Generate summary
            summary = self.summarize_content(content)
            result['summary'] = summary
            
            # Extract action items
            action_items = self.extract_action_items(content)
            
            # Determine destination and process
            if self.is_done(content):
                # Move to Done folder
                new_content = self.add_completion_date(content)
                
                # Write updated content
                temp_path = self.done_path / file_path.name
                with open(temp_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                # Remove original
                file_path.unlink()
                
                result['success'] = True
                result['destination'] = 'Done'
                
                # Update dashboard
                self.update_dashboard(file_path.name, summary, 'Done')
                
            elif self.is_actionable(content):
                # Move to Needs_Action folder
                new_content = self.add_todo_list(content, action_items)
                
                # Write updated content
                temp_path = self.needs_action_path / file_path.name
                with open(temp_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                # Remove original
                file_path.unlink()
                
                result['success'] = True
                result['destination'] = 'Needs_Action'
                
                # Update dashboard
                self.update_dashboard(file_path.name, summary, 'Needs_Action')
                
            else:
                # Default: move to Done (no action needed)
                new_content = content + f"\n\n*Processed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n"
                
                temp_path = self.done_path / file_path.name
                with open(temp_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                file_path.unlink()
                
                result['success'] = True
                result['destination'] = 'Done'
                
                # Update dashboard
                self.update_dashboard(file_path.name, summary, 'Done')
            
        except Exception as e:
            result['error'] = str(e)
        
        return result


def main():
    """Test the processor directly."""
    processor = InboxProcessor()
    
    # Process any files currently in Inbox
    inbox = Path("Inbox")
    if inbox.exists():
        files = list(inbox.glob("*.md"))
        if files:
            print(f"Found {len(files)} file(s) to process:\n")
            for f in files:
                print(f"Processing: {f.name}")
                result = processor.process_file(f)
                if result['success']:
                    print(f"  [OK] Moved to {result['destination']}/")
                    summary = result['summary'][:100] + "..." if len(result['summary']) > 100 else result['summary']
                    print(f"  Summary: {summary}")
                else:
                    print(f"  [ERROR] {result['error']}")
                print()
        else:
            print("No files in Inbox.")
    else:
        print("Inbox folder not found.")


if __name__ == "__main__":
    main()
