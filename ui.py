"""
AI Employee - Web UI
Simple web interface for the AI Employee System.
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
from pathlib import Path
from datetime import datetime
import os

# Change to script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class AIUIHandler(SimpleHTTPRequestHandler):
    
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(self.get_dashboard_html().encode('utf-8'))
        elif self.path == '/api/status':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(self.get_status()).encode('utf-8'))
        elif self.path == '/api/process':
            self.process_inbox()
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'success'}).encode('utf-8'))
        else:
            super().do_GET()
    
    def get_status(self):
        folders = ['Inbox', 'Needs_Action', 'Done', 'Logs', 'Skills']
        status = {}
        for folder in folders:
            path = Path(folder)
            count = len(list(path.glob('*.md'))) if path.exists() else 0
            status[folder] = count
        
        # Get recent activity
        dashboard = Path('Dashboard.md')
        activity = []
        if dashboard.exists():
            content = dashboard.read_text(encoding='utf-8')
            for line in content.split('\n'):
                if 'Processed **' in line:
                    activity.append(line.strip())
        
        status['activity'] = activity[-5:]  # Last 5 activities
        return status
    
    def process_inbox(self):
        from inbox_processor import InboxProcessor
        processor = InboxProcessor()
        inbox = Path('Inbox')
        if inbox.exists():
            for f in inbox.glob('*.md'):
                processor.process_file(f)
    
    def get_dashboard_html(self):
        status = self.get_status()
        
        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Employee Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            min-height: 100vh;
            color: #fff;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            text-align: center;
            padding: 30px 0;
            border-bottom: 1px solid #333;
            margin-bottom: 30px;
        }}
        
        header h1 {{
            font-size: 2.5em;
            background: linear-gradient(90deg, #00d9ff, #00ff88);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }}
        
        header p {{
            color: #888;
            font-size: 1.1em;
        }}
        
        .status-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .status-card {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }}
        
        .status-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0, 217, 255, 0.2);
        }}
        
        .status-card.inbox {{ border-color: #ff6b6b; }}
        .status-card.action {{ border-color: #ffd93d; }}
        .status-card.done {{ border-color: #6bcb77; }}
        .status-card.logs {{ border-color: #4d96ff; }}
        .status-card.skills {{ border-color: #9b59b6; }}
        
        .status-card .icon {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .status-card .count {{
            font-size: 3em;
            font-weight: bold;
            display: block;
        }}
        
        .status-card .label {{
            color: #888;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .actions {{
            text-align: center;
            margin-bottom: 30px;
        }}
        
        .btn {{
            background: linear-gradient(90deg, #00d9ff, #00ff88);
            color: #1a1a2e;
            border: none;
            padding: 15px 40px;
            font-size: 1.1em;
            border-radius: 30px;
            cursor: pointer;
            font-weight: bold;
            transition: transform 0.3s, box-shadow 0.3s;
            margin: 10px;
        }}
        
        .btn:hover {{
            transform: scale(1.05);
            box-shadow: 0 5px 20px rgba(0, 217, 255, 0.4);
        }}
        
        .btn-secondary {{
            background: rgba(255, 255, 255, 0.1);
            color: #fff;
        }}
        
        .section {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .section h2 {{
            margin-bottom: 20px;
            color: #00d9ff;
            font-size: 1.5em;
        }}
        
        .activity-list {{
            list-style: none;
        }}
        
        .activity-list li {{
            padding: 15px;
            background: rgba(0, 0, 0, 0.2);
            border-radius: 8px;
            margin-bottom: 10px;
            border-left: 3px solid #00d9ff;
            font-size: 0.9em;
            color: #ccc;
        }}
        
        .file-list {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 15px;
        }}
        
        .file-item {{
            background: rgba(0, 0, 0, 0.2);
            padding: 15px;
            border-radius: 8px;
            border-left: 3px solid #6bcb77;
        }}
        
        .file-item.inbox {{ border-color: #ff6b6b; }}
        .file-item.action {{ border-color: #ffd93d; }}
        
        .file-item .name {{
            font-weight: bold;
            margin-bottom: 5px;
            color: #fff;
        }}
        
        .file-item .meta {{
            font-size: 0.8em;
            color: #666;
        }}
        
        .refresh-info {{
            text-align: center;
            color: #666;
            font-size: 0.85em;
            margin-top: 20px;
        }}
        
        @keyframes pulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.5; }}
        }}
        
        .processing {{
            animation: pulse 1s infinite;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🤖 AI Employee Dashboard</h1>
            <p>Automated Task Management System</p>
        </header>
        
        <div class="status-grid">
            <div class="status-card inbox">
                <div class="icon">📥</div>
                <span class="count" id="inbox-count">{status['Inbox']}</span>
                <span class="label">Inbox</span>
            </div>
            <div class="status-card action">
                <div class="icon">⏳</div>
                <span class="count" id="action-count">{status['Needs_Action']}</span>
                <span class="label">Needs Action</span>
            </div>
            <div class="status-card done">
                <div class="icon">✅</div>
                <span class="count" id="done-count">{status['Done']}</span>
                <span class="label">Done</span>
            </div>
            <div class="status-card logs">
                <div class="icon">📋</div>
                <span class="count" id="logs-count">{status['Logs']}</span>
                <span class="label">Logs</span>
            </div>
            <div class="status-card skills">
                <div class="icon">📚</div>
                <span class="count" id="skills-count">{status['Skills']}</span>
                <span class="label">Skills</span>
            </div>
        </div>
        
        <div class="actions">
            <button class="btn" onclick="processInbox()" id="process-btn">⚡ Process Inbox</button>
            <button class="btn btn-secondary" onclick="refreshData()">🔄 Refresh</button>
        </div>
        
        <div class="section">
            <h2>📊 Recent Activity</h2>
            <ul class="activity-list" id="activity-list">
                {''.join(f'<li>{act}</li>' for act in status['activity']) if status['activity'] else '<li>No recent activity</li>'}
            </ul>
        </div>
        
        <div class="section">
            <h2>📁 Files in Needs Action</h2>
            <div class="file-list" id="action-files">
                {self.get_file_list('Needs_Action')}
            </div>
        </div>
        
        <div class="section">
            <h2>✅ Completed Files</h2>
            <div class="file-list" id="done-files">
                {self.get_file_list('Done')}
            </div>
        </div>
        
        <p class="refresh-info">Auto-refreshes every 5 seconds | Last updated: {datetime.now().strftime('%H:%M:%S')}</p>
    </div>
    
    <script>
        async function refreshData() {{
            const response = await fetch('/api/status');
            const data = await response.json();
            
            document.getElementById('inbox-count').textContent = data.Inbox;
            document.getElementById('action-count').textContent = data.Needs_Action;
            document.getElementById('done-count').textContent = data.Done;
            document.getElementById('logs-count').textContent = data.Logs;
            document.getElementById('skills-count').textContent = data.Skills;
            
            // Update activity list
            const activityList = document.getElementById('activity-list');
            if (data.activity.length > 0) {{
                activityList.innerHTML = data.activity.map(a => `<li>${{a}}</li>`).join('');
            }}
        }}
        
        async function processInbox() {{
            const btn = document.getElementById('process-btn');
            btn.classList.add('processing');
            btn.textContent = 'Processing...';
            
            await fetch('/api/process');
            
            btn.classList.remove('processing');
            btn.textContent = '⚡ Process Inbox';
            
            setTimeout(refreshData, 500);
        }}
        
        // Auto refresh every 5 seconds
        setInterval(refreshData, 5000);
    </script>
</body>
</html>'''
        return html
    
    def get_file_list(self, folder):
        path = Path(folder)
        if not path.exists():
            return '<p>No files</p>'
        
        files = list(path.glob('*.md'))
        if not files:
            return '<p>No files</p>'
        
        html = ''
        for f in files:
            html += f'''
            <div class="file-item {folder.lower().replace("_", "-")}">
                <div class="name">{f.stem.replace("_", " ")}</div>
                <div class="meta">Modified: {datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d %H:%M')}</div>
            </div>
            '''
        return html


def run_server(port=8080):
    server = HTTPServer(('localhost', port), AIUIHandler)
    print(f"\n{'='*50}")
    print("       AI EMPLOYEE - WEB UI")
    print(f"{'='*50}")
    print(f"\nServer running at: http://localhost:{port}")
    print(f"Project folder: {os.getcwd()}")
    print(f"\nPress Ctrl+C to stop the server\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.shutdown()


if __name__ == '__main__':
    run_server()
