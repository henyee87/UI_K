"""
Multi-Client Auditor Server
Single entry point for auditor.aitomate.it.com

Routes:
  /                     → UI-K chatroom (proxied to localhost:8080)
  /dashboard            → Engagement listing
  /AWP_{slug}/          → Audit working papers viewer
  /AWP_{slug}/api/...   → Viewer API endpoints
  Everything else       → Proxied to UI-K (localhost:8080)

Usage: python auditor_server.py
"""

import base64
import http.server
import json
import mimetypes
import os
import re
import urllib.parse
import urllib.request
import urllib.error
from datetime import datetime

PORT = 8090
UIK_PORT = 8080  # UI-K Node.js app
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
CLIENTS_DIR = os.path.join(PROJECT_ROOT, 'Clients')
SKILLS_DIR = os.path.join(PROJECT_ROOT, '.claude', 'skills')

# Ensure MIME types
mimetypes.add_type('application/vnd.openxmlformats-officedocument.wordprocessingml.document', '.docx')
mimetypes.add_type('application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', '.xlsx')
mimetypes.add_type('application/pdf', '.pdf')
mimetypes.add_type('text/markdown', '.md')


def discover_engagements():
    """Find all AWP_* engagement folders under Clients/."""
    if not os.path.isdir(CLIENTS_DIR):
        return []
    results = []
    for d in sorted(os.listdir(CLIENTS_DIR)):
        eng_dir = os.path.join(CLIENTS_DIR, d)
        if d.startswith('AWP_') and os.path.isdir(eng_dir):
            master_path = os.path.join(eng_dir, 'master_data.json')
            if os.path.exists(master_path):
                results.append(d)
    return results


def read_engagement_meta(slug):
    """Read metadata from master_data.json for dashboard display."""
    eng_dir = os.path.join(CLIENTS_DIR, slug)
    master_path = os.path.join(eng_dir, 'master_data.json')
    meta = {
        'slug': slug,
        'name': slug.replace('AWP_', '').replace('_', ' '),
        'fye': '',
        'framework': '',
        'wp_count': 0,
        'last_modified': '',
    }
    try:
        with open(master_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        company = data.get('company', {})
        meta['name'] = company.get('name', meta['name'])
        meta['fye'] = company.get('financial_year_end', '')
        meta['framework'] = company.get('reporting_framework', '')
        count = 0
        for folder in os.listdir(eng_dir):
            folder_path = os.path.join(eng_dir, folder)
            if os.path.isdir(folder_path) and re.match(r'^[A-Z]_', folder):
                for fname in os.listdir(folder_path):
                    if fname.endswith('.md'):
                        count += 1
        meta['wp_count'] = count
        mtime = os.path.getmtime(master_path)
        meta['last_modified'] = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M')
    except Exception:
        pass
    return meta


def transform_master_data(raw):
    """Transform nested domain master_data.json into flat {variables, categories} viewer format."""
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

    variables['current_date'] = {
        'value': datetime.now().strftime('%d %B %Y'),
        'label': 'Current Date', 'category': 'metadata', 'format': 'text'
    }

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


def generate_dashboard_html(engagements_meta):
    """Generate the dashboard HTML page."""
    cards_html = ''
    for meta in engagements_meta:
        initials = ''.join(w[0] for w in meta['name'].split()[:3] if w).upper()
        cards_html += f'''
        <a href="/{meta['slug']}/" class="card">
            <div class="card-avatar">{initials}</div>
            <div class="card-body">
                <h2>{meta['name']}</h2>
                <div class="card-meta">
                    <span class="badge badge-blue">{meta['framework'] or 'N/A'}</span>
                    <span class="badge badge-gray">FYE: {meta['fye'] or 'N/A'}</span>
                </div>
                <div class="card-stats">
                    <span>{meta['wp_count']} working papers</span>
                    <span>Updated: {meta['last_modified'] or 'N/A'}</span>
                </div>
            </div>
            <div class="card-arrow">
                <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path d="M9 18l6-6-6-6"/>
                </svg>
            </div>
        </a>'''

    if not engagements_meta:
        cards_html = '''
        <div class="empty-state">
            <svg width="64" height="64" fill="none" stroke="#94a3b8" stroke-width="1.5" viewBox="0 0 24 24">
                <path d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-6l-2-2H5a2 2 0 00-2 2z"/>
            </svg>
            <h3>No engagements found</h3>
            <p>Create an engagement folder under <code>Clients/AWP_*/</code> with a <code>master_data.json</code> to get started.</p>
        </div>'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Auditor Dashboard</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f1f5f9;
            min-height: 100vh;
        }}
        header {{
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #e2e8f0;
            padding: 32px 40px;
            border-bottom: 3px solid #7c3aed;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        header h1 {{
            font-size: 24px;
            font-weight: 700;
            color: #fff;
            margin-bottom: 4px;
        }}
        header p {{
            font-size: 14px;
            color: #94a3b8;
        }}
        header .domain {{
            color: #60a5fa;
            font-family: monospace;
            font-size: 13px;
        }}
        .back-link {{
            color: #60a5fa;
            text-decoration: none;
            font-size: 13px;
            padding: 8px 16px;
            border: 1px solid #334155;
            border-radius: 8px;
            transition: all 0.2s;
        }}
        .back-link:hover {{
            background: #334155;
            color: #fff;
        }}
        .container {{
            max-width: 900px;
            margin: 32px auto;
            padding: 0 24px;
        }}
        .section-title {{
            font-size: 14px;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 16px;
        }}
        .card {{
            display: flex;
            align-items: center;
            gap: 20px;
            background: #fff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 12px;
            text-decoration: none;
            color: inherit;
            transition: all 0.2s;
            cursor: pointer;
        }}
        .card:hover {{
            border-color: #7c3aed;
            box-shadow: 0 4px 16px rgba(124, 58, 237, 0.1);
            transform: translateY(-1px);
        }}
        .card-avatar {{
            width: 52px;
            height: 52px;
            background: linear-gradient(135deg, #7c3aed 0%, #4f46e5 100%);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
            font-weight: 700;
            font-size: 16px;
            flex-shrink: 0;
        }}
        .card-body {{ flex: 1; }}
        .card-body h2 {{
            font-size: 17px;
            font-weight: 600;
            color: #1e293b;
            margin-bottom: 6px;
        }}
        .card-meta {{
            display: flex;
            gap: 8px;
            margin-bottom: 6px;
        }}
        .badge {{
            font-size: 11px;
            font-weight: 600;
            padding: 2px 10px;
            border-radius: 10px;
        }}
        .badge-blue {{ background: #dbeafe; color: #1d4ed8; }}
        .badge-gray {{ background: #f1f5f9; color: #475569; }}
        .card-stats {{
            font-size: 12px;
            color: #94a3b8;
            display: flex;
            gap: 16px;
        }}
        .card-arrow {{
            color: #cbd5e1;
            flex-shrink: 0;
        }}
        .card:hover .card-arrow {{ color: #7c3aed; }}
        .empty-state {{
            text-align: center;
            padding: 60px 40px;
            color: #94a3b8;
        }}
        .empty-state h3 {{
            color: #475569;
            font-size: 18px;
            margin: 16px 0 8px;
        }}
        .empty-state code {{
            background: #f1f5f9;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 13px;
        }}
        .footer {{
            text-align: center;
            padding: 32px;
            font-size: 12px;
            color: #94a3b8;
        }}
    </style>
</head>
<body>
    <header>
        <div>
            <h1>Auditor Dashboard</h1>
            <p>Audit Engagement Portal &mdash; <span class="domain">auditor.aitomate.it.com</span></p>
        </div>
        <a href="/" class="back-link">&larr; Back to Chatroom</a>
    </header>
    <div class="container">
        <div class="section-title">Engagements ({len(engagements_meta)})</div>
        {cards_html}
    </div>
    <div class="footer">
        Powered by UI-K Audit Assistant &bull; {datetime.now().strftime('%Y')}
    </div>
</body>
</html>'''


class AuditorHandler(http.server.BaseHTTPRequestHandler):
    """Multi-client audit server with UI-K reverse proxy."""

    def _is_engagement_route(self, path):
        """Check if path starts with an AWP_ engagement slug."""
        parts = path.strip('/').split('/', 1)
        if not parts or not parts[0]:
            return False
        slug = parts[0]
        return slug.startswith('AWP_') and os.path.isdir(os.path.join(CLIENTS_DIR, slug))

    def _parse_engagement_route(self, path):
        """Parse engagement route into (slug, rest)."""
        parts = path.strip('/').split('/', 1)
        slug = parts[0]
        rest = '/' + parts[1] if len(parts) > 1 else '/'
        return slug, rest

    def _engagement_dir(self, slug):
        return os.path.join(CLIENTS_DIR, slug)

    def _send_json(self, code, data):
        body = json.dumps(data).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self._no_cache()
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, code, html):
        body = html.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self._no_cache()
        self.end_headers()
        self.wfile.write(body)

    def _no_cache(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')

    def _read_body(self):
        content_length = int(self.headers.get('Content-Length', 0))
        return self.rfile.read(content_length)

    def _safe_path(self, eng_dir, relative_path):
        """Resolve path and ensure it stays within engagement directory."""
        resolved = os.path.realpath(os.path.join(eng_dir, relative_path.lstrip('/')))
        if not resolved.startswith(os.path.realpath(eng_dir)):
            return None
        return resolved

    # ==================== REVERSE PROXY TO UI-K ====================

    def _proxy_to_uik(self, method='GET', body=None):
        """Forward request to UI-K Node.js server on localhost:UIK_PORT."""
        target_url = f'http://localhost:{UIK_PORT}{self.path}'
        try:
            headers = {}
            for key in self.headers:
                if key.lower() not in ('host', 'connection'):
                    headers[key] = self.headers[key]
            headers['Host'] = f'localhost:{UIK_PORT}'

            req = urllib.request.Request(
                target_url,
                data=body,
                headers=headers,
                method=method
            )

            with urllib.request.urlopen(req, timeout=30) as resp:
                resp_body = resp.read()
                self.send_response(resp.status)
                # Forward response headers
                for key, val in resp.getheaders():
                    if key.lower() not in ('transfer-encoding', 'connection'):
                        self.send_header(key, val)
                self.end_headers()
                self.wfile.write(resp_body)

        except urllib.error.HTTPError as e:
            resp_body = e.read()
            self.send_response(e.code)
            for key, val in e.headers.items():
                if key.lower() not in ('transfer-encoding', 'connection'):
                    self.send_header(key, val)
            self.end_headers()
            self.wfile.write(resp_body)
        except urllib.error.URLError:
            self._send_html(502, '''<!DOCTYPE html><html><body style="font-family:sans-serif;text-align:center;padding:60px;">
                <h2>UI-K Chat App is not running</h2>
                <p>Start the Node.js server on port 8080 first.</p>
                <p><a href="/dashboard">Go to Auditor Dashboard</a></p>
            </body></html>''')
        except Exception as e:
            self.send_error(502, f'Proxy error: {str(e)}')

    # ==================== GET ====================

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        # /dashboard → engagement listing
        if path == '/dashboard' or path == '/dashboard/':
            slugs = discover_engagements()
            metas = [read_engagement_meta(s) for s in slugs]
            self._send_html(200, generate_dashboard_html(metas))
            return

        # /api/engagements → JSON list
        if path == '/api/engagements':
            slugs = discover_engagements()
            metas = [read_engagement_meta(s) for s in slugs]
            self._send_json(200, {'engagements': metas})
            return

        # /AWP_*/ → engagement routes
        if self._is_engagement_route(path):
            slug, rest = self._parse_engagement_route(path)
            eng_dir = self._engagement_dir(slug)

            # /{slug}/ → redirect to viewer
            if rest == '/':
                self.send_response(302)
                self.send_header('Location', f'/{slug}/audit_viewer.html')
                self.end_headers()
                return

            # /{slug}/audit_viewer.html → serve with path rewriting
            if rest == '/audit_viewer.html':
                self._serve_viewer(slug)
                return

            # /{slug}/api/* → API endpoints
            if rest.startswith('/api/'):
                if rest == '/api/master':
                    self._api_master_get(eng_dir)
                elif rest == '/api/files':
                    self._api_files(eng_dir)
                elif rest == '/api/attachments':
                    self._api_attachments(eng_dir)
                elif rest == '/api/skills':
                    self._api_skills()
                elif rest.startswith('/api/skills/'):
                    skill_id = rest[len('/api/skills/'):]
                    self._api_skill_detail(skill_id)
                else:
                    self.send_error(404, 'API endpoint not found')
                return

            # /{slug}/{path} → static files
            self._serve_static(slug, rest)
            return

        # Everything else → proxy to UI-K chatroom
        self._proxy_to_uik('GET')

    # ==================== PUT ====================

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if self._is_engagement_route(path):
            slug, rest = self._parse_engagement_route(path)
            eng_dir = self._engagement_dir(slug)

            if rest == '/api/master':
                self._api_master_put(eng_dir)
            elif rest == '/api/save':
                self._api_save(eng_dir)
            elif rest == '/api/upload':
                self._api_upload(eng_dir)
            else:
                self._send_json(405, {'error': 'Method not allowed'})
            return

        # Proxy PUT to UI-K
        body = self._read_body()
        self._proxy_to_uik('PUT', body)

    # ==================== POST ====================

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if self._is_engagement_route(path):
            slug, rest = self._parse_engagement_route(path)
            if rest == '/api/chat':
                self._api_chat()
            else:
                self._send_json(405, {'error': 'Method not allowed'})
            return

        # Proxy POST to UI-K
        body = self._read_body()
        self._proxy_to_uik('POST', body)

    # ==================== OPTIONS (CORS) ====================

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    # ==================== HEAD ====================

    def do_HEAD(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if self._is_engagement_route(path):
            slug, rest = self._parse_engagement_route(path)
            if rest == '/':
                self.send_response(302)
                self.send_header('Location', f'/{slug}/audit_viewer.html')
                self.end_headers()
                return
        # Proxy HEAD to UI-K
        self._proxy_to_uik('HEAD')

    # ==================== VIEWER ====================

    def _serve_viewer(self, slug):
        eng_dir = self._engagement_dir(slug)
        viewer_path = os.path.join(eng_dir, 'audit_viewer.html')
        if not os.path.isfile(viewer_path):
            self.send_error(404, 'Viewer not found for this engagement')
            return
        try:
            with open(viewer_path, 'r', encoding='utf-8') as f:
                html = f.read()
            # Rewrite absolute /api/ paths to relative api/ so they resolve under /{slug}/
            html = html.replace("fetch('/api/", "fetch('api/")
            html = html.replace("'/api/", "'api/")
            self._send_html(200, html)
        except Exception as e:
            self.send_error(500, str(e))

    # ==================== STATIC FILES ====================

    def _serve_static(self, slug, path):
        eng_dir = self._engagement_dir(slug)
        file_path = self._safe_path(eng_dir, path)
        if not file_path or not os.path.isfile(file_path):
            self.send_error(404, 'File not found')
            return

        content_type, _ = mimetypes.guess_type(file_path)
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            self.send_response(200)
            self.send_header('Content-Type', content_type or 'application/octet-stream')
            self.send_header('Content-Length', str(len(data)))
            self._no_cache()
            self.end_headers()
            self.wfile.write(data)
        except Exception as e:
            self.send_error(500, str(e))

    # ==================== API: master_data.json ====================

    def _api_master_get(self, eng_dir):
        master_path = os.path.join(eng_dir, 'master_data.json')
        try:
            if os.path.exists(master_path):
                with open(master_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                if 'variables' not in data:
                    data = transform_master_data(data)
                self._send_json(200, data)
            else:
                self._send_json(200, {
                    '_meta': {'version': '1.0'},
                    'variables': {},
                    'categories': {}
                })
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    def _api_master_put(self, eng_dir):
        try:
            body = self._read_body()
            data = json.loads(body.decode('utf-8'))
            master_path = os.path.join(eng_dir, 'master_data.json')
            if '_meta' in data:
                data['_meta']['lastModified'] = datetime.now().isoformat()
            with open(master_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            self._send_json(200, {'status': 'ok'})
        except json.JSONDecodeError:
            self._send_json(400, {'error': 'Invalid JSON'})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    # ==================== API: files ====================

    @staticmethod
    def _wp_sort_key(fname):
        """Sort: parent WP (E4_) before sub-WPs (E4.1_, E4.2_) before companion (E4-S_)."""
        m = re.match(r'^([A-Z]\d+)(?:\.(\d+)|-([\w]+))?', fname)
        if m:
            base = m.group(1)
            if m.group(2):
                return (base, int(m.group(2)), '', fname)
            elif m.group(3):
                return (base, 9000, m.group(3), fname)
            else:
                return (base, 0, '', fname)
        return (fname, 0, '', fname)

    def _api_files(self, eng_dir):
        try:
            files = []
            for folder in sorted(os.listdir(eng_dir)):
                folder_path = os.path.join(eng_dir, folder)
                if os.path.isdir(folder_path) and re.match(r'^[A-Z]_', folder):
                    for fname in sorted(os.listdir(folder_path), key=self._wp_sort_key):
                        if fname.endswith('.md'):
                            files.append({'folder': folder, 'file': fname})
            self._send_json(200, {'files': files})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    # ==================== API: attachments ====================

    def _api_attachments(self, eng_dir):
        try:
            attachments = []
            for folder in sorted(os.listdir(eng_dir)):
                folder_path = os.path.join(eng_dir, folder)
                if os.path.isdir(folder_path) and re.match(r'^[A-Z]_', folder):
                    for fname in sorted(os.listdir(folder_path)):
                        if fname.endswith('.docx') or fname.endswith('.pdf'):
                            fpath = os.path.join(folder_path, fname)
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

    # ==================== API: save (.md file edits + review notes) ====================

    def _api_save(self, eng_dir):
        try:
            body = self._read_body()
            data = json.loads(body.decode('utf-8'))
            folder = data.get('folder', '')
            filename = data.get('file', '')
            content = data.get('content', '')

            if not re.match(r'^[A-Z]_[A-Za-z_]+$', folder):
                self._send_json(400, {'error': 'Invalid folder name'})
                return
            if not re.match(r'^[A-Za-z0-9_-]+\.md$', filename):
                self._send_json(400, {'error': 'Invalid filename'})
                return

            filepath = os.path.join(eng_dir, folder, filename)
            if not os.path.exists(filepath):
                self._send_json(404, {'error': 'File not found'})
                return

            safe = self._safe_path(eng_dir, os.path.join(folder, filename))
            if not safe:
                self._send_json(403, {'error': 'Access denied'})
                return

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            self._send_json(200, {'status': 'ok'})
        except json.JSONDecodeError:
            self._send_json(400, {'error': 'Invalid JSON'})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    # ==================== API: upload (.docx/.pdf) ====================

    def _api_upload(self, eng_dir):
        try:
            body = self._read_body()
            data = json.loads(body.decode('utf-8'))
            folder = data.get('folder', '')
            filename = data.get('file', '')
            file_data = data.get('data', '')

            if not re.match(r'^[A-Z]_[A-Za-z_]+$', folder):
                self._send_json(400, {'error': 'Invalid folder name'})
                return
            if not re.match(r'^[A-Za-z0-9_\-\.]+\.(pdf|docx)$', filename):
                self._send_json(400, {'error': 'Invalid filename'})
                return

            folder_path = os.path.join(eng_dir, folder)
            if not os.path.isdir(folder_path):
                self._send_json(404, {'error': 'Folder not found'})
                return

            file_bytes = base64.b64decode(file_data)
            filepath = os.path.join(folder_path, filename)
            with open(filepath, 'wb') as f:
                f.write(file_bytes)

            self._send_json(200, {
                'status': 'ok', 'folder': folder,
                'file': filename, 'size': len(file_bytes)
            })
        except base64.binascii.Error:
            self._send_json(400, {'error': 'Invalid base64 data'})
        except json.JSONDecodeError:
            self._send_json(400, {'error': 'Invalid JSON'})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    # ==================== API: chat (Anthropic proxy) ====================

    def _api_chat(self):
        try:
            body = self._read_body()
            data = json.loads(body.decode('utf-8'))
            api_key = data.get('apiKey', '')
            if not api_key:
                self._send_json(400, {'error': 'API key is required'})
                return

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

    # ==================== API: skills ====================

    def _api_skills(self):
        try:
            result = []
            if os.path.isdir(SKILLS_DIR):
                for name in sorted(os.listdir(SKILLS_DIR)):
                    skill_file = os.path.join(SKILLS_DIR, name, 'SKILL.md')
                    if os.path.isfile(skill_file):
                        with open(skill_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        lines = content.count('\n') + 1
                        heading = name
                        for line in content.split('\n'):
                            if line.startswith('# '):
                                heading = line[2:].strip()
                                break
                        result.append({'id': name, 'name': heading, 'lines': lines})
            self._send_json(200, {'skills': result})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    def _api_skill_detail(self, skill_id):
        try:
            if not re.match(r'^[a-z0-9-]+$', skill_id):
                self._send_json(400, {'error': 'Invalid skill ID'})
                return
            skill_file = os.path.join(SKILLS_DIR, skill_id, 'SKILL.md')
            if not os.path.isfile(skill_file):
                self._send_json(404, {'error': 'Skill not found'})
                return
            with open(skill_file, 'r', encoding='utf-8') as f:
                content = f.read()
            self._send_json(200, {'id': skill_id, 'content': content})
        except Exception as e:
            self._send_json(500, {'error': str(e)})

    # ==================== Logging ====================

    def log_message(self, format, *args):
        super().log_message(format, *args)


if __name__ == '__main__':
    server = http.server.ThreadingHTTPServer(('', PORT), AuditorHandler)
    print(f'========================================')
    print(f'  Auditor Platform Server')
    print(f'  Local:  http://localhost:{PORT}')
    print(f'  Public: https://auditor.aitomate.it.com')
    print(f'========================================')
    print(f'  /              -> UI-K Chatroom (proxy -> :{UIK_PORT})')
    print(f'  /dashboard     -> Engagement Dashboard')
    print(f'  /AWP_*/        -> Working Papers Viewer')
    print(f'========================================')
    print(f'  Clients dir: {CLIENTS_DIR}')
    engagements = discover_engagements()
    if engagements:
        print(f'  Engagements: {len(engagements)}')
        for e in engagements:
            print(f'    - {e}')
    else:
        print(f'  No engagements found yet.')
    print(f'========================================')
    print(f'  Press Ctrl+C to stop.')
    print()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped.')
