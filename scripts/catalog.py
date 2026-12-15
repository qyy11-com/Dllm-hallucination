"""Validate the bibliography and render its views using only the standard library."""
import argparse
import csv
import io
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    'text-detection': 'Text-only hallucination detection',
    'text-verification': 'Diffusion language models as text verifiers',
    'text-mitigation': 'Text-only hallucination mitigation',
    'text-analysis': 'Text hallucination mechanisms and evaluation',
    'text-grounding': 'Source-grounded text generation and repair',
    'visual-detection': 'Visual hallucination detection and evaluation',
    'multimodal': 'Visual mitigation through token selection and ordering',
    'visual-states': 'Visual mitigation through attention and hidden states',
    'visual-repair': 'Visual verification and correction',
}
NAV_LABELS = {
    'text-detection': 'Detection', 'text-verification': 'External text verification',
    'text-mitigation': 'Mitigation', 'text-analysis': 'Analysis', 'text-grounding': 'Source faithfulness',
    'visual-detection': 'Detection and evaluation', 'multimodal': 'Token selection',
    'visual-states': 'Attention and hidden states', 'visual-repair': 'Verification and correction',
}
STATUS = {
    'published': 'Published', 'accepted': 'Accepted', 'preprint': 'Preprint',
    'unverified': 'Anonymous manuscript (venue unverified)',
    'submission': 'Anonymous submission (archived abstract)',
}
TASKS = {'detection', 'verification', 'mitigation', 'retrieval', 'steering',
         'trajectory-search', 'analysis', 'evaluation', 'faithfulness',
         'grounding', 'representation-editing', 'benchmark'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def iso_date(value, partial=False):
    pattern = r'\d{4}(?:-\d{2}(?:-\d{2})?)?' if partial else r'\d{4}-\d{2}-\d{2}'
    require(isinstance(value, str) and re.fullmatch(pattern, value), f'Invalid date: {value}')
    date.fromisoformat(value + ('-01-01' if len(value) == 4 else '-01' if len(value) == 7 else ''))


def validate(data):
    require(data.get('schema_version') == 2, 'Unsupported schema version')
    iso_date(data['last_reviewed'])
    papers = data['papers']
    require(isinstance(papers, list) and papers, 'Empty bibliography')
    required = {'id', 'short_name', 'title', 'authors', 'date', 'date_type', 'group', 'tasks',
                'summary_en', 'summary_zh', 'method_zh', 'caveat_zh', 'arxiv_id', 'paper_url',
                'publication_status', 'venue', 'venue_url', 'code_url', 'project_url',
                'code_status', 'sources', 'checked', 'evidence_en', 'archive_url'}
    seen = {key: set() for key in ('id', 'title', 'arxiv_id', 'paper_url')}
    for p in papers:
        require(set(p) == required, f"Unexpected/missing fields in {p.get('id')}: {set(p) ^ required}")
        key = p['id']
        require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', key), f'Invalid id: {key}')
        for field in ('short_name', 'title', 'summary_en', 'evidence_en', 'summary_zh', 'method_zh', 'caveat_zh'):
            require(isinstance(p[field], str) and p[field].strip(), f'{key}: empty {field}')
        for field in seen:
            value = p[field]
            if value is None:
                continue
            normalized = re.sub(r'\W+', '', value).casefold() if field == 'title' else value
            require(normalized not in seen[field], f'{key}: duplicate {field}: {value}')
            seen[field].add(normalized)
        require(p['group'] in GROUPS, f'{key}: unknown group')
        require(p['publication_status'] in STATUS, f'{key}: invalid status')
        require(isinstance(p['authors'], list) and p['authors'] and all(isinstance(a, str) and a.strip() for a in p['authors']), f'{key}: missing authors')
        require(isinstance(p['tasks'], list) and p['tasks'] and set(p['tasks']) <= TASKS, f'{key}: invalid tasks')
        require(len(set(p['tasks'])) == len(p['tasks']), f'{key}: duplicate task')
        iso_date(p['checked'])
        require(p['checked'] <= data['last_reviewed'], f'{key}: checked after review date')
        if p['date'] is None:
            require(p['date_type'] == 'unknown', f'{key}: null date needs unknown date_type')
        else:
            iso_date(p['date'], partial=True)
            require(p['date_type'] in {'arxiv_submitted', 'proceedings_published', 'openreview_created'}, f'{key}: invalid date_type')
            require(p['date'] <= p['checked'], f'{key}: future source date')
        require(isinstance(p['sources'], list) and p['sources'] and len(set(p['sources'])) == len(p['sources']), f'{key}: missing/duplicate sources')
        for url in [p['paper_url'], p['venue_url'], p['code_url'], p['project_url'], p['archive_url']] + p['sources']:
            if url is not None:
                require(isinstance(url, str) and urlparse(url).scheme == 'https' and bool(urlparse(url).netloc), f'{key}: invalid URL {url}')
        require(p['paper_url'] and p['paper_url'] in p['sources'], f'{key}: paper URL missing from sources')
        if p['publication_status'] in {'published', 'accepted'}:
            require(p['venue'] and p['venue_url'] and p['venue_url'] in p['sources'], f'{key}: venue needs supporting source')
        else:
            require(not p['venue'] and not p['venue_url'], f'{key}: unconfirmed venue')
        if p['publication_status'] == 'submission':
            require(p['authors'] == ['Anonymous'] and p['date_type'] == 'openreview_created'
                    and p['archive_url'] and p['archive_url'] in p['sources'], f'{key}: missing submission evidence')
        else:
            require(p['archive_url'] is None and p['date_type'] != 'openreview_created', f'{key}: stale submission metadata')
        for link in ('code_url', 'project_url'):
            require(not p[link] or p[link] in p['sources'], f'{key}: {link} missing from sources')
        require(p['code_status'] == ('author_link' if p['code_url'] else 'not_verified'), f'{key}: inconsistent code status')
        if p['arxiv_id']:
            require(re.fullmatch(r'\d{4}\.\d{4,5}', p['arxiv_id']), f'{key}: use versionless arXiv ID')
            require(p['paper_url'] == 'https://arxiv.org/abs/' + p['arxiv_id'], f'{key}: arXiv URL mismatch')
    require('tracedet' in seen['id'], 'The seed paper TraceDet must be retained')


def ordered(papers):
    return sorted(papers, key=lambda p: (list(GROUPS).index(p['group']), p['id'] != 'tracedet', p['date'] is None, p['date'] or '', p['id']))


def md(value):
    return value.replace('|', '\\|').replace('\n', ' ')


def venue(p):
    if p['venue']:
        return f"[{p['venue']}]({p['venue_url']}) ({STATUS[p['publication_status']].lower()})"
    return STATUS[p['publication_status']]


def render_tables(papers):
    lines = []
    for group, title in GROUPS.items():
        entries = [p for p in papers if p['group'] == group]
        lines += [f'<a id="{group}"></a>', '', f'## {title} ({len(entries)})', '']
        if group == 'text-detection':
            others = [f"[{p['short_name']}]({p['paper_url']})" for p in papers
                      if p['group'] in ('text-mitigation', 'text-analysis') and 'detection' in p['tasks']]
            lines += ['These papers estimate the risk that a diffusion model’s own answer is wrong.', '']
            if others:
                lines += ['**Related detection experiments** · ' + ' · '.join(others), '']
        if group == 'text-verification':
            lines += ['Here the diffusion model scores supplied text. Its original generator can be a different model.', '']
        if group == 'text-grounding':
            lines += ['The source document, graph or table defines which claims the output can support.', '']
        lines += ['| Date | Paper and resources | Method and evidence |', '| --- | --- | --- |']
        for p in entries:
            resources = [venue(p)]
            if p['archive_url']:
                resources.append(f"[Abstract record]({p['archive_url']})")
            if p['code_url']:
                resources.append(f"[Code]({p['code_url']})")
            if p['project_url']:
                resources.append(f"[Project]({p['project_url']})")
            resources.append(f"[Notes](docs/NOTES.zh-CN.md#{p['id']})")
            name = '' if p['short_name'].lower() in p['title'].lower() else f"**{md(p['short_name'])}** · "
            lines.append(f"| {p['date'] or 'Unknown'} | {name}[{md(p['title'])}]({p['paper_url']})<br>{' · '.join(resources)} | {md(p['summary_en'])}<br>_{md(p['evidence_en'])}_ |")
        lines.append('')
    return '\n'.join(lines).rstrip()


def bib_escape(value):
    return ''.join({'&': r'\&', '%': r'\%', '_': r'\_', '#': r'\#', '{': r'\{', '}': r'\}'}.get(c, c) for c in value)


def render_bib(papers):
    lines = ['% Generated from data/papers.json. arXiv entries cite the preprint; venue status is recorded in note.', '']
    for p in papers:
        fields = [('title', '{' + bib_escape(p['title']) + '}'),
                  ('author', ' and '.join(bib_escape(a) for a in p['authors']))]
        if p['date']:
            fields.append(('year', p['date'][:4]))
        fields.append(('url', p['paper_url']))
        if p['arxiv_id']:
            fields += [('eprint', p['arxiv_id']), ('archivePrefix', 'arXiv')]
        note = STATUS[p['publication_status']] + (': ' + p['venue'] if p['venue'] else '')
        if p['date'] is None:
            note += ' (publication date unverified)'
        fields.append(('note', bib_escape(note)))
        lines += ['@misc{' + p['id'].replace('-', '_') + ',',
                  *[f'  {k} = {{{v}}},' for k, v in fields], '}', '']
    return '\n'.join(lines)


def render_notes(papers, reviewed):
    lines = ['# 扩散语言模型幻觉论文笔记', '', f'最后核对：{reviewed}。由 `data/papers.json` 生成。', '',
             '以下为基于原始摘要、论文文本或正式出版页面的简短归纳，并非逐篇复现报告。方法限制包括原文范围与编者建议；不将跨设置的指标直接排名。代码链接已追溯到作者资源，未进行实验复现。', '']
    for group, title in GROUPS.items():
        lines += [f'## {title}', '']
        for p in (p for p in papers if p['group'] == group):
            lines += [f'<a id="{p["id"]}"></a>', '', f'### {p["short_name"]}', '',
                      f'[{p["title"]}]({p["paper_url"]})', '',
                      f'- 作者：{"; ".join(p["authors"])}',
                      f'- 来源日期：{p["date"] or "未核实"}；发表状态：{venue(p)}',
                      f'- 贡献：{p["summary_zh"]}', f'- 方法：{p["method_zh"]}',
                      f'- 实验依据：{p["evidence_en"]}',
                      f'- 阅读边界：{p["caveat_zh"]}',
                      '- 核对来源：' + ' · '.join(f'[来源 {i}]({url})' for i, url in enumerate(p['sources'], 1)), '']
    return '\n'.join(lines)


def artifacts(data):
    papers = ordered(data['papers'])
    readme = (ROOT / 'templates/README.md').read_text(encoding='utf-8')
    def navigation(text_only):
        return ' · '.join(f'[{NAV_LABELS[key]} ({sum(p["group"] == key for p in papers)})](#{key})'
                          for key in GROUPS if key.startswith('text-') == text_only)
    for key, value in {'DATE': data['last_reviewed'], 'CORE_COUNT': len(papers),
                       'TEXT_NAV': navigation(True), 'VISUAL_NAV': navigation(False),
                       'ABSTRACT_COUNT': sum(bool(p['archive_url']) for p in papers),
                       'TABLES': render_tables(papers)}.items():
        readme = readme.replace('{{' + key + '}}', str(value))
    require(not re.search(r'\{\{[A-Z_]+\}\}', readme), 'Unresolved template marker')
    require(not re.search(r'[\u4e00-\u9fff]', readme), 'README must remain English')
    output = io.StringIO(newline='')
    fields = ['id', 'group', 'tasks', 'date', 'date_type', 'title', 'authors', 'publication_status',
              'venue', 'paper_url', 'venue_url', 'archive_url', 'code_url', 'summary_en', 'evidence_en', 'checked']
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    for p in papers:
        row = {field: p[field] for field in fields}
        row['tasks'] = ', '.join(p['tasks'])
        row['authors'] = '; '.join(p['authors'])
        writer.writerow(row)
    return {'README.md': readme, 'references.bib': render_bib(papers),
            'data/papers.csv': output.getvalue(), 'docs/NOTES.zh-CN.md': render_notes(papers, data['last_reviewed'])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate and fail if generated views are stale; do not write files.')
    args = parser.parse_args()
    data = json.loads((ROOT / 'data/papers.json').read_text(encoding='utf-8'))
    validate(data)
    stale = []
    for name, content in artifacts(data).items():
        target = ROOT / name
        if args.check:
            if not target.exists() or target.read_text(encoding='utf-8') != content:
                stale.append(name)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf-8', newline='\n')
    require(not stale, 'Stale generated files; run python scripts/catalog.py: ' + ', '.join(stale))
    print(f"{'Checked' if args.check else 'Generated'} {len(data['papers'])} records and 4 bibliography views.")


if __name__ == '__main__':
    main()
