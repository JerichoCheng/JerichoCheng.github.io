#!/usr/bin/env python3
"""Exercise the real Hugo shortcode and publication gates using synthetic test media."""
import base64
import copy
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('media_gate', ROOT/'scripts/check-media.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

def main():
    explicit = len(sys.argv) > 1
    directory = Path(sys.argv[1]) if explicit else Path(tempfile.mkdtemp(prefix='media-fixtures-'))
    directory.mkdir(parents=True, exist_ok=True)
    root, output = directory/'site', directory/'public'
    shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('.git', 'node_modules', 'public', 'resources', '.hugo_build.lock'), dirs_exist_ok=True)
    # The synthetic media fixtures exercise the media gate, independently from writing approval.
    (root/'layouts/_partials/writing/check-public.html').write_text('')
    target = root/'static/media/test-fixture'
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT/'tests/fixtures/media-pattern.mp4', target/'pattern.mp4')
    (target/'poster.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="90"><rect width="160" height="90" fill="#16343a"/><text x="10" y="45" fill="white" font-size="14">Synthetic test</text></svg>')
    (target/'LICENSE.txt').write_text('Self-authored synthetic fixture, test-only. No experimental evidence.\n')
    for lang in ('en','zh'):
        (target/f'{lang}.vtt').write_text('WEBVTT\n\n00:00.000 --> 00:02.000\nSynthetic playback verification\n')
    media = json.loads((root/'data/media.json').read_text())
    register=root/'docs/portfolio-g2-1/evidence-register.json'
    registry=json.loads(register.read_text());claim=copy.deepcopy(next(c for c in registry['claims'] if c['claim_id']=='G21-MEDIA-01'))
    claim.update(candidate_page='/posts/media-browser-fixture/',source_kind='self-authored synthetic verification',source_date='2026-12-08',verified_at='2026-12-08',validation_scope='Temporary browser playback and rendering fixture',reason='Self-authored test content, never production research evidence',claim_id='FIXTURE-MEDIA',claim_en='Self-authored synthetic verification pattern, not experimental evidence.',claim_zh='自制合成验证图案，不是实验依据。',contribution='Synthetic test fixture creation',limitations=['Temporary test build only'],public_url='https://github.com/JerichoCheng/JerichoCheng.github.io',pinned_ref='temporary-test-fixture',decision='PUBLIC',permission_status='PUBLIC')
    registry['claims'].append(claim);register.write_text(json.dumps(registry,ensure_ascii=False))
    m = dict(media_id='synthetic-video-fixture',kind='video',path='/media/test-fixture/pattern.mp4',poster='/media/test-fixture/poster.svg',tracks={x:f'/media/test-fixture/{x}.vtt' for x in ('en','zh')},width=160,height=90,source_url='https://github.com/JerichoCheng/JerichoCheng.github.io',rights='Self-authored synthetic test fixture',license_url='/media/test-fixture/LICENSE.txt',license_label='Fixture terms',permission_status='PUBLIC_APPROVED',approved_scope='Synthetic temporary test build only; no production content',date='2026-12-08',mode='conceptual_diagram',claim_ids=['FIXTURE-MEDIA'],source_page='/media-source-fixture',source_anchor='fixture-source',original_sha256=sha(target/'pattern.mp4'),derived_sha256=sha(target/'pattern.mp4'),processing='FFmpeg testsrc2; no research data')
    for lang in ('en','zh'):
        m[lang]=dict(alt='Synthetic video test pattern',caption='Synthetic test pattern, not robot evidence.',source_label='Fixture source',transcript='A changing synthetic color pattern verifies native video controls. This is a test fixture.',transcript_label='Text description',download_label='Open test video')
    m['file_sha256']={'/media/test-fixture/'+p.name:sha(p) for p in target.iterdir()}
    m['approval']=dict(reference='self-authored-temporary-fixture',date='2026-12-08',scope=m['approved_scope'],asset_sha256=m['derived_sha256'],bundle_sha256=gate.bundle_digest(m))
    for lang in ('en','zh'):
        (root/f'content/media-source-fixture.{lang}.md').write_text('---\ntitle: Synthetic source verification\n---\n\n## Source {#fixture-source}\n\nSelf-authored test fixture only.\n')
    media[m['media_id']]=m
    # Exercise chart fallback/data-table and screenshot variants through the same template.
    (target/'chart.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="90"><rect x="20" y="20" width="50" height="50" fill="#17647a"/><text x="80" y="50">1</text></svg>')
    (target/'fallback.png').write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='))
    for kind in ('chart','screenshot'):
        item=copy.deepcopy(m);item.update(media_id='synthetic-'+kind+'-fixture',kind=kind,path='/media/test-fixture/chart.svg' if kind=='chart' else '/media/test-fixture/fallback.png')
        for k in ('poster','tracks'):item.pop(k)
        if kind=='chart':item['fallback']='/media/test-fixture/fallback.png'
        for lang in ('en','zh'):
            item[lang]['full_size_label']='Open full size'
            if kind=='chart':item[lang]['table']={'caption':'Synthetic count, not experimental data','headers':['Category','Count'],'rows':[['Fixture',1]]}
        item['derived_sha256']=sha(target/Path(item['path']).name)
        item['file_sha256']={'/media/test-fixture/'+p.name:sha(p) for p in target.iterdir()}
        item['approval']['asset_sha256']=item['derived_sha256'];item['approval']['bundle_sha256']=gate.bundle_digest(item)
        media[item['media_id']]=item
    source=root/'data/media.json'
    def save(d): source.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    save(media)
    for lang in ('en','zh'):
        (root/f'content/posts/media-browser-fixture.{lang}.md').write_text('---\ntitle: Synthetic media verification\ndate: 2025-01-01\n---\n\n{{< evidence-media "synthetic-video-fixture" >}}\n\n{{< evidence-gallery >}}\n{{< evidence-media "synthetic-chart-fixture" >}}\n{{< evidence-media "synthetic-screenshot-fixture" >}}\n{{< /evidence-gallery >}}\n')
    assert gate.validate(root)==0
    p=subprocess.run(['hugo','--source',str(root),'--destination',str(output),'--baseURL','http://127.0.0.1:1343/','--minify'],capture_output=True,text=True)
    assert p.returncode==0,p.stderr
    for lang,prefix in [('en','en/'),('zh','')]:
        html=(output/(prefix+'posts/media-browser-fixture/index.html')).read_text()
        assert '/'+prefix+'media-source-fixture/#fixture-source' in html,'Source link lost locale'
    print('Positive media fixture passed: localized source page and stable anchor')
    checks=[('missing-claims',lambda x:x.update(claim_ids=[]),'missing claim'),('unknown-claim',lambda x:x.update(claim_ids=['FIXTURE-UNKNOWN']),'unknown indirect claim'),('unknown-mode',lambda x:x.update(mode='unknown'),'unknown mode'),('no-approval',lambda x:x.update(permission_status='OWNER_APPROVAL_PENDING'),'unapproved'),('missing-locale',lambda x:x['zh'].pop('caption'),'missing locale'),('caption-version',lambda x:x['en'].update(caption='Changed after approval'),'approval bundle'),('path-leak',lambda x:x.update(processing='/home/private/source'),'private locator'),('missing-file',lambda x:x.update(path='/media/test-fixture/missing.mp4'),'missing asset'),('companion-version',lambda x:x['file_sha256'].update({'/media/test-fixture/en.vtt':'0'*64}),'approval bundle')]
    for name,mutate,needle in checks:
        changed=copy.deepcopy(media);mutate(changed[m['media_id']])
        if name not in ('caption-version','companion-version'): changed[m['media_id']]['approval']['bundle_sha256']=gate.bundle_digest(changed[m['media_id']])
        save(changed)
        r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
        assert r.returncode and needle in r.stderr,(name,r.stderr)
        print('Negative media fixture rejected:',name)
    save(media)
    for ext in ('webp','svg','json','mp4'):
        unexpected=target/('unregistered.'+ext);unexpected.write_bytes(b'not approved')
        r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
        assert r.returncode and 'Unregistered public media' in r.stderr
        print('Negative media fixture rejected: unregistered-'+ext);unexpected.unlink()
    changed=copy.deepcopy(media);changed['armpi-first-grasp']['en']['caption']='Altered legacy claim';save(changed)
    r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
    assert r.returncode and 'legacy review bundle changed' in r.stderr
    print('Negative media fixture rejected: legacy-key-bypass');save(media)
    for field in ('fallback','table'):
        changed=copy.deepcopy(media);item=changed['synthetic-chart-fixture']
        if field=='table':item['zh'].pop('table')
        else:item.pop('fallback')
        item['approval']['bundle_sha256']=gate.bundle_digest(item);save(changed)
        r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
        assert r.returncode,field+' incorrectly accepted'
        print('Negative media fixture rejected: chart-'+field);save(media)
    claim['permission_status']='OWNER_APPROVAL_PENDING';registry['claims'][-1]=claim;register.write_text(json.dumps(registry,ensure_ascii=False))
    r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
    assert r.returncode and 'unapproved indirect claim' in r.stderr
    print('Negative media fixture rejected: unapproved-indirect-claim')
    claim['permission_status']='PUBLIC';registry['claims'][-1]=claim;register.write_text(json.dumps(registry,ensure_ascii=False))
    changed=copy.deepcopy(media);item=changed[m['media_id']];item['source_page']='/missing-source-fixture';item['approval']['bundle_sha256']=gate.bundle_digest(item);save(changed)
    r=subprocess.run(['hugo','--source',str(root),'--destination',str(directory/'invalid-source')],capture_output=True,text=True)
    assert r.returncode and 'missing source page' in r.stdout+r.stderr
    print('Negative media fixture rejected: missing-localized-source-page');save(media)
    # Asset corruption and indirect authorization are separate checks, not just bundle changes.
    original=(target/'en.vtt').read_bytes();(target/'en.vtt').write_text('WEBVTT\n\nchanged\n')
    r=subprocess.run([sys.executable,str(ROOT/'scripts/check-media.py'),str(root)],capture_output=True,text=True)
    assert r.returncode and 'companion hash' in r.stderr;print('Negative media fixture rejected: companion-file-corruption');(target/'en.vtt').write_bytes(original)
    print('Synthetic video fixture:', output)
    if not explicit: shutil.rmtree(directory)

if __name__=='__main__': main()
