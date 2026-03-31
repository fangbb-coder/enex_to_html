import os
import re
import html
import base64
import uuid
import warnings
from bs4 import BeautifulSoup
from pathlib import Path

warnings.filterwarnings('ignore')

def escape_filename(name):
    return re.sub(r'[<>:"/\\|?*]', '_', name)

def enex_to_html(enex_path, output_path, resources_dir):
    with open(enex_path, 'r', encoding='utf-8') as f:
        content = f.read()

    soup = BeautifulSoup(content, 'xml')
    notes = soup.find_all('note')

    html_parts = []
    html_parts.append('''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Evernote Export</title>
<style>
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; }
.note { border: 1px solid #ddd; margin: 20px 0; padding: 20px; border-radius: 8px; }
.note-title { font-size: 1.4em; font-weight: bold; margin-bottom: 10px; color: #333; }
.note-meta { font-size: 0.85em; color: #666; margin-bottom: 15px; }
.note-content { line-height: 1.6; }
.note-content img { max-width: 100%; height: auto; }
.note-content en-todo { display: inline-block; width: 18px; height: 18px; border: 2px solid #333; border-radius: 3px; margin-right: 5px; vertical-align: middle; }
.note-content en-todo[checked="true"] { background: #4a9; }
</style>
</head>
<body>
<h1>Evernote Export</h1>
''')

    for note in notes:
        title_tag = note.find('title')
        title = html.escape(title_tag.get_text()) if title_tag else 'Untitled'

        created_tag = note.find('created')
        created = created_tag.get_text()[:10] if created_tag else ''

        updated_tag = note.find('updated')
        updated = updated_tag.get_text()[:10] if updated_tag else ''

        content_tag = note.find('content')
        note_content = ''
        if content_tag:
            inner = content_tag.decode_contents()
            inner = inner.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
            content_soup = BeautifulSoup(inner, 'xml')

            resources = note.find_all('resource')
            resource_filenames = []
            
            for i, res in enumerate(resources):
                mime_tag = res.find('mime')
                mime = mime_tag.get_text() if mime_tag else 'image/png'
                ext = '.png' if 'image/png' in mime else '.jpg' if 'image/jpeg' in mime else '.bin'
                
                filename_tag = res.find('file-name')
                if filename_tag:
                    filename = filename_tag.get_text()
                    if not filename.endswith(ext):
                        filename = f"{os.path.splitext(filename)[0]}{ext}"
                else:
                    filename = f"image_{i+1}{ext}"
                
                filename = escape_filename(filename)
                resource_filenames.append(filename)

                data = res.find('data')
                if data and data.get('encoding') == 'base64':
                    try:
                        img_data = base64.b64decode(data.get_text().strip())
                        img_path = Path(resources_dir) / filename
                        with open(img_path, 'wb') as imgf:
                            imgf.write(img_data)
                    except Exception as e:
                        print(f" Img decode error: {e}")

            en_media_tags = content_soup.find_all('en-media')
            for i, en_media in enumerate(en_media_tags):
                if i < len(resource_filenames):
                    img_tag = content_soup.new_tag('img')
                    img_tag['src'] = f"resources/{resource_filenames[i]}"
                    img_tag['style'] = 'max-width:100%;height:auto;'
                    en_media.replace_with(img_tag)

            note_content = str(content_soup)

        tag_names = [t.get_text() for t in note.find_all('tag')]

        html_parts.append(f'''<div class="note">
<div class="note-title">{title}</div>
<div class="note-meta">Created: {created} | Updated: {updated} | Tags: {', '.join(tag_names)}</div>
<div class="note-content">{note_content}</div>
</div>
''')

    html_parts.append('</body></html>')

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(html_parts))

def process_folder(enex_dir, html_dir):
    enex_dir = Path(enex_dir)
    html_dir = Path(html_dir)
    html_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for enex_file in enex_dir.rglob('*.enex'):
        rel_path = enex_file.relative_to(enex_dir)
        html_subdir = html_dir / rel_path.parent.name
        html_subdir.mkdir(exist_ok=True)

        html_filename = escape_filename(rel_path.stem) + '.html'
        html_path = html_subdir / html_filename

        resources_subdir = html_subdir / 'resources'
        resources_subdir.mkdir(exist_ok=True)

        try:
            enex_to_html(enex_file, html_path, resources_subdir)
            print(f"OK: {rel_path}")
            count += 1
        except Exception as e:
            print(f"FAIL: {rel_path} - {e}")

    print(f"\nDone: {count} files")

if __name__ == '__main__':
    process_folder(r'D:\ever\agent\test\enex_export', r'D:\ever\agent\test\html_export3')