#!/usr/bin/env python3
"""
Simple HTTP server for the Audit Working Papers Viewer.
Serves static files and provides API endpoints for file listing.
"""

import http.server
import json
import os
import sys
import webbrowser
import urllib.parse
from pathlib import Path

PORT = 8000
BASE_DIR = Path(__file__).parent.resolve()

class AuditViewerHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == '/api/files':
            self.send_file_list()
        elif parsed.path in ('/api/master_data', '/api/master'):
            self.send_master_data()
        elif parsed.path == '/' or parsed.path == '':
            self.path = '/audit_viewer.html'
            super().do_GET()
        else:
            super().do_GET()

    def send_file_list(self):
        files = []
        for root, dirs, filenames in os.walk(BASE_DIR):
            # Skip source, T_Templates, __pycache__
            rel_root = os.path.relpath(root, BASE_DIR)
            if rel_root.startswith('source') or rel_root.startswith('T_Templates') or rel_root.startswith('__'):
                continue
            for fname in sorted(filenames):
                if fname.endswith('.md') and fname != '00_Index.md':
                    rel_path = os.path.relpath(os.path.join(root, fname), BASE_DIR)
                    rel_path = rel_path.replace('\\', '/')
                    # Extract section from folder name
                    parts = rel_path.split('/')
                    section = parts[0] if len(parts) > 1 else 'Root'
                    files.append({
                        'folder': section,
                        'file': fname
                    })

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps({'files': files}).encode())

    def send_master_data(self):
        md_path = BASE_DIR / 'master_data.json'
        if md_path.exists():
            raw = json.loads(md_path.read_text(encoding='utf-8'))
            transformed = self.transform_master_data(raw)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(transformed).encode())
        else:
            self.send_response(404)
            self.end_headers()

    @staticmethod
    def transform_master_data(raw):
        """Transform nested master_data.json into the flat {variables, categories} format the viewer expects."""
        variables = {}
        categories = {}

        # Human-readable category labels
        cat_labels = {
            'company': 'Company Information',
            'directors': 'Directors',
            'shareholders': 'Shareholders',
            'sofp': 'Statement of Financial Position',
            'soci': 'Statement of Comprehensive Income',
            'audit': 'Audit Parameters',
            'ppe_schedule': 'PPE Schedule',
            'bank': 'Bank & Cash',
            'related_parties': 'Related Parties',
            'director_account': 'Director Account',
            'related_company_account': 'Related Company Accounts',
            'deposits_prepayments': 'Deposits & Prepayments',
            'other_creditors_accruals': 'Other Creditors & Accruals',
            'payroll': 'Payroll',
            'prior_year': 'Prior Year',
            'tax': 'Tax',
            'scf': 'Statement of Cash Flows',
            'metadata': 'Metadata',
        }

        def flatten(obj, prefix, category):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    key = f"{prefix}.{k}" if prefix else k
                    if isinstance(v, dict):
                        flatten(v, key, category)
                    elif isinstance(v, list):
                        variables[key] = {
                            'value': '; '.join(str(i) for i in v),
                            'label': key.replace('_', ' ').title(),
                            'category': category,
                            'format': 'text'
                        }
                    else:
                        fmt = 'number' if isinstance(v, (int, float)) and not isinstance(v, bool) else 'text'
                        variables[key] = {
                            'value': v,
                            'label': key.replace('_', ' ').title(),
                            'category': category,
                            'format': fmt
                        }

        for section, content in raw.items():
            cat_key = section
            categories[cat_key] = {'label': cat_labels.get(cat_key, cat_key.replace('_', ' ').title())}
            if isinstance(content, dict):
                flatten(content, section, cat_key)
            else:
                variables[section] = {
                    'value': content,
                    'label': section.replace('_', ' ').title(),
                    'category': cat_key,
                    'format': 'text'
                }

        # Add current_date variable
        from datetime import date
        variables['current_date'] = {
            'value': date.today().strftime('%d %B %Y'),
            'label': 'Current Date',
            'category': 'metadata',
            'format': 'text'
        }

        # Add non-prefixed aliases for leaf-level numeric variables
        # so {{total_assets}} resolves as well as {{sofp.total_assets}}
        aliases = {}
        for key, var in variables.items():
            leaf = key.rsplit('.', 1)[-1] if '.' in key else key
            # Only add alias if not already taken (first-come wins)
            if leaf not in variables and leaf not in aliases:
                aliases[leaf] = var
        variables.update(aliases)

        return {
            '_meta': {
                'lastModified': raw.get('metadata', {}).get('generated_date', ''),
                'source': 'master_data.json'
            },
            'variables': variables,
            'categories': categories
        }

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT

    os.chdir(str(BASE_DIR))

    with http.server.HTTPServer(('', port), AuditViewerHandler) as httpd:
        url = f'http://localhost:{port}'
        print(f'\n  Audit Working Papers Viewer')
        print(f'  Client: ABC Sdn. Bhd. | FYE: 31 May 2025')
        print(f'  ─────────────────────────────────────────')
        print(f'  Server running at: {url}')
        print(f'  Press Ctrl+C to stop\n')

        try:
            webbrowser.open(url)
        except Exception:
            pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\n  Server stopped.')
            httpd.server_close()

if __name__ == '__main__':
    main()
