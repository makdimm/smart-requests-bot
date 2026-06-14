import http.server
import json
import os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
from urllib.parse import urlparse

SUBMISSIONS_FILE = "/root/.openclaw/workspace/landing-bot/submissions.json"
TO_EMAIL = "makdim1993@gmail.com"

class ContactHandler(http.server.BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        if self.path != '/api/contact':
            self.send_response(404)
            self.end_headers()
            return
        
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body)
        except:
            self.send_response(400)
            self.end_headers()
            return
        
        name = data.get('name', '—')
        contact = data.get('contact', '—')
        message = data.get('message', '—')
        ts = datetime.now().isoformat()
        
        # Save to file
        entry = {"name": name, "contact": contact, "message": message, "timestamp": ts}
        submissions = []
        if os.path.exists(SUBMISSIONS_FILE):
            with open(SUBMISSIONS_FILE) as f:
                submissions = json.load(f)
        submissions.append(entry)
        with open(SUBMISSIONS_FILE, 'w') as f:
            json.dump(submissions, f, ensure_ascii=False, indent=2)
        
        # Try to send email
        try:
            self._send_email(name, contact, message)
        except Exception as e:
            print(f"Email failed: {e}")
        
        # Respond
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())
    
    def _send_email(self, name, contact, message):
        # SMTP settings — uses local sendmail or external SMTP
        msg = MIMEText(
            f"Имя: {name}\nКонтакты: {contact}\nСообщение:\n{message}",
            _charset='utf-8'
        )
        msg['Subject'] = f'Заявка с сайта НейроПульс от {name}'
        msg['From'] = 'noreply@neuropulse.ai'
        msg['To'] = TO_EMAIL
        
        # Try local sendmail first
        try:
            import subprocess
            p = subprocess.Popen(['/usr/sbin/sendmail', '-t'], stdin=subprocess.PIPE)
            p.communicate(msg.as_string().encode())
        except:
            pass

    def log_message(self, format, *args):
        pass  # Suppress logs

if __name__ == '__main__':
    server = http.server.HTTPServer(('0.0.0.0', 8081), ContactHandler)
    print('Contact API on :8081')
    server.serve_forever()
