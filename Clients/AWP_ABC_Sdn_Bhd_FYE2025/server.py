"""
Audit Working Papers Viewer - Local Server
Serves static files, handles PUT requests to save .md file edits,
and proxies AI chat requests to the Anthropic API.
Usage: python server.py
"""

import base64
import http.server
import json
import mimetypes
import os
import re
import urllib.request
import urllib.error
import glob as globmod
from datetime import datetime


# Ensure MIME types for document files
mimetypes.add_type('application/vnd.openxmlformats-officedocument.wordprocessingml.document', '.docx')
mimetypes.add_type('application/pdf', '.pdf')


class AuditViewerHandler(http.server.SimpleHTTPRequestHandler):

    def do_PUT(self):
        if self.path == '/api/master':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length)
                data = json.loads(body.decode('utf-8'))

                master_path = os.path.join(os.getcwd(), 'master_data.json')

                if '_meta' in data:
                    data['_meta']['lastModified'] = datetime.now().isoformat()

                with open(master_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)

                self._send_json(200, {'status': 'ok'})

            except json.JSONDecodeError:
                self._send_json(400, {'error': 'Invalid JSON'})
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path == '/api/upload':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length)
                data = json.loads(body.decode('utf-8'))

                folder = data.get('folder', '')
                filename = data.get('file', '')
                file_data = data.get('data', '')

                # Validate folder name pattern
                if not re.match(r'^[A-Z]_[A-Za-z_]+$', folder):
                    self._send_json(400, {'error': 'Invalid folder name'})
                    return

                # Validate filename pattern (.docx or .pdf)
                if not re.match(r'^[A-Za-z0-9_\-\.]+\.(pdf|docx)$', filename):
                    self._send_json(400, {'error': 'Invalid filename (must be .pdf or .docx)'})
                    return

                folder_path = os.path.join(os.getcwd(), folder)
                if not os.path.isdir(folder_path):
                    self._send_json(404, {'error': 'Folder not found'})
                    return

                # Decode base64 and write file
                file_bytes = base64.b64decode(file_data)
                filepath = os.path.join(folder_path, filename)
                with open(filepath, 'wb') as f:
                    f.write(file_bytes)

                self._send_json(200, {
                    'status': 'ok',
                    'folder': folder,
                    'file': filename,
                    'size': len(file_bytes)
                })

            except base64.binascii.Error:
                self._send_json(400, {'error': 'Invalid base64 data'})
            except json.JSONDecodeError:
                self._send_json(400, {'error': 'Invalid JSON'})
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path == '/api/save':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length)
                data = json.loads(body.decode('utf-8'))

                folder = data.get('folder', '')
                filename = data.get('file', '')
                content = data.get('content', '')

                # Validate folder name pattern (e.g. A_Planning, C_Assets)
                if not re.match(r'^[A-Z]_[A-Za-z_]+$', folder):
                    self._send_json(400, {'error': 'Invalid folder name'})
                    return

                # Validate filename pattern (e.g. A1_Planning_Memo.md)
                if not re.match(r'^[A-Za-z0-9_-]+\.md$', filename):
                    self._send_json(400, {'error': 'Invalid filename'})
                    return

                filepath = os.path.join(os.getcwd(), folder, filename)

                # Only allow overwriting existing files
                if not os.path.exists(filepath):
                    self._send_json(404, {'error': 'File not found'})
                    return

                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)

                self._send_json(200, {'status': 'ok'})

            except json.JSONDecodeError:
                self._send_json(400, {'error': 'Invalid JSON'})
            except Exception as e:
                self._send_json(500, {'error': str(e)})
        else:
            self._send_json(405, {'error': 'Method not allowed'})

    def do_POST(self):
        if self.path == '/api/chat':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length)
                data = json.loads(body.decode('utf-8'))

                api_key = data.get('apiKey', '')
                if not api_key:
                    self._send_json(400, {'error': 'API key is required'})
                    return

                # Build request payload for Anthropic API
                payload = {
                    'model': data.get('model', 'claude-sonnet-4-20250514'),
                    'max_tokens': data.get('max_tokens', 8192),
                    'messages': data.get('messages', []),
                }
                if data.get('system'):
                    payload['system'] = data['system']
                if data.get('tools'):
                    payload['tools'] = data['tools']

                req_body = json.dumps(payload).encode('utf-8')
                req = urllib.request.Request(
                    'https://api.anthropic.com/v1/messages',
                    data=req_body,
                    headers={
                        'Content-Type': 'application/json',
                        'x-api-key': api_key,
                        'anthropic-version': '2023-06-01',
                    },
                    method='POST'
                )

                try:
                    with urllib.request.urlopen(req, timeout=120) as resp:
                        result = resp.read().decode('utf-8')
                        self.send_response(200)
                        self.send_header('Content-Type', 'application/json')
                        self.send_header('Access-Control-Allow-Origin', '*')
                        self.end_headers()
                        self.wfile.write(result.encode('utf-8'))
                except urllib.error.HTTPError as e:
                    error_body = e.read().decode('utf-8')
                    self._send_json(e.code, {'error': error_body})
                except urllib.error.URLError as e:
                    self._send_json(502, {'error': str(e.reason)})

            except json.JSONDecodeError:
                self._send_json(400, {'error': 'Invalid JSON'})
            except Exception as e:
                self._send_json(500, {'error': str(e)})
        else:
            self._send_json(405, {'error': 'Method not allowed'})

    def do_GET(self):
        if self.path == '/api/master':
            try:
                master_path = os.path.join(os.getcwd(), 'master_data.json')
                if os.path.exists(master_path):
                    with open(master_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    # Auto-detect format: if no 'variables' key, it's nested domain format
                    if 'variables' not in data:
                        data = self._transform_master_data(data)
                    self._send_json(200, data)
                else:
                    self._send_json(200, {
                        '_meta': {'version': '1.0'},
                        'variables': {},
                        'categories': {}
                    })
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path == '/api/files':
            try:
                files = []
                def wp_sort_key(fname):
                    """Sort: parent WP (E4_) → sub-WPs (E4.1_, E4.2_) → companion (E4-S_).
                    Parse ref prefix and assign sub-order:
                      E4_ = (E4, 0, '')    E4.1_ = (E4, 1, '')
                      E4.2_ = (E4, 2, '')  E4-S_ = (E4, 9000, 'S')
                    """
                    m = re.match(r'^([A-Z]\d+)(?:\.(\d+)|-([\w]+))?', fname)
                    if m:
                        base = m.group(1)
                        if m.group(2):  # sub-WP like E4.1
                            return (base, int(m.group(2)), '', fname)
                        elif m.group(3):  # companion like E4-S
                            return (base, 9000, m.group(3), fname)
                        else:  # parent like E4
                            return (base, 0, '', fname)
                    return (fname, 0, '', fname)
                for folder in sorted(os.listdir('.')):
                    if os.path.isdir(folder) and re.match(r'^[A-Z]_', folder):
                        for fname in sorted(os.listdir(folder), key=wp_sort_key):
                            if fname.endswith('.md'):
                                files.append({'folder': folder, 'file': fname})
                self._send_json(200, {'files': files})
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path == '/api/attachments':
            try:
                attachments = []
                for folder in sorted(os.listdir('.')):
                    if os.path.isdir(folder) and re.match(r'^[A-Z]_', folder):
                        for fname in sorted(os.listdir(folder)):
                            if fname.endswith('.docx') or fname.endswith('.pdf'):
                                fpath = os.path.join(folder, fname)
                                stat = os.stat(fpath)
                                attachments.append({
                                    'folder': folder,
                                    'filename': fname,
                                    'size': stat.st_size,
                                    'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                                })
                self._send_json(200, {'attachments': attachments})
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path == '/api/skills':
            try:
                skills_dir = os.path.join(os.getcwd(), '..', '..', '.claude', 'skills')
                skills_dir = os.path.normpath(skills_dir)
                result = []
                if os.path.isdir(skills_dir):
                    for name in sorted(os.listdir(skills_dir)):
                        skill_file = os.path.join(skills_dir, name, 'SKILL.md')
                        if os.path.isfile(skill_file):
                            with open(skill_file, 'r', encoding='utf-8') as f:
                                content = f.read()
                            lines = content.count('\n') + 1
                            # Extract first heading as display name
                            heading = name
                            for line in content.split('\n'):
                                if line.startswith('# '):
                                    heading = line[2:].strip()
                                    break
                            result.append({'id': name, 'name': heading, 'lines': lines})
                self._send_json(200, {'skills': result})
            except Exception as e:
                self._send_json(500, {'error': str(e)})

        elif self.path.startswith('/api/skills/'):
            try:
                skill_id = self.path[len('/api/skills/'):]
                if not re.match(r'^[a-z0-9-]+$', skill_id):
                    self._send_json(400, {'error': 'Invalid skill ID'})
                    return
                skills_dir = os.path.join(os.getcwd(), '..', '..', '.claude', 'skills')
                skill_file = os.path.normpath(os.path.join(skills_dir, skill_id, 'SKILL.md'))
                if not os.path.isfile(skill_file):
                    self._send_json(404, {'error': 'Skill not found'})
                    return
                with open(skill_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                self._send_json(200, {'id': skill_id, 'content': content})
            except Exception as e:
                self._send_json(500, {'error': str(e)})
        else:
            super().do_GET()

    @staticmethod
    def _transform_master_data(raw):
        """Transform nested domain master_data.json into flat {variables, categories} viewer format.

        The agent generates master_data.json in a readable nested structure like:
            { "company": { "name": "..." }, "sofp": { "total_assets": 123 } }
        The viewer expects a flat structure with dot-notation keys:
            { "variables": { "company.name": { "value": "...", ... } }, "categories": {...} }
        This method bridges the two formats automatically.
        """
        variables = {}
        categories = {}

        cat_labels = {
            'company': 'Company Information', 'directors': 'Directors',
            'shareholders': 'Shareholders', 'sofp': 'Statement of Financial Position',
            'soci': 'Statement of Comprehensive Income', 'audit': 'Audit Parameters',
            'ppe_schedule': 'PPE Schedule', 'bank': 'Bank & Cash',
            'related_parties': 'Related Parties', 'director_account': 'Director Account',
            'related_company_account': 'Related Company Accounts',
            'deposits_prepayments': 'Deposits & Prepayments',
            'other_creditors_accruals': 'Other Creditors & Accruals',
            'payroll': 'Payroll', 'prior_year': 'Prior Year',
            'tax': 'Tax', 'scf': 'Statement of Cash Flows', 'metadata': 'Metadata',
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
                            'category': category, 'format': 'text'
                        }
                    else:
                        fmt = 'number' if isinstance(v, (int, float)) and not isinstance(v, bool) else 'text'
                        variables[key] = {
                            'value': v, 'label': key.replace('_', ' ').title(),
                            'category': category, 'format': fmt
                        }

        for section, content in raw.items():
            categories[section] = {'label': cat_labels.get(section, section.replace('_', ' ').title())}
            if isinstance(content, dict):
                flatten(content, section, section)
            else:
                variables[section] = {
                    'value': content, 'label': section.replace('_', ' ').title(),
                    'category': section, 'format': 'text'
                }

        # Add current_date variable
        variables['current_date'] = {
            'value': datetime.now().strftime('%d %B %Y'),
            'label': 'Current Date', 'category': 'metadata', 'format': 'text'
        }

        # Add non-prefixed aliases so {{total_assets}} works alongside {{sofp.total_assets}}
        aliases = {}
        for key, var in variables.items():
            leaf = key.rsplit('.', 1)[-1] if '.' in key else key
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
        # Disable browser caching so viewer always loads fresh files
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def _send_json(self, code, data):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def log_message(self, format, *args):
        # Log all requests
        super().log_message(format, *args)


if __name__ == '__main__':
    PORT = 8000
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = http.server.ThreadingHTTPServer(('', PORT), AuditViewerHandler)
    print(f'Audit Viewer Server running on http://localhost:{PORT}')
    print(f'Serving files from: {os.getcwd()}')
    print('Press Ctrl+C to stop.')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped.')