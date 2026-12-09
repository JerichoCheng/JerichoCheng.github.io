#!/usr/bin/env python3
"""Exercise the production gate on synthetic bilingual articles in a temporary source tree."""
import copy
import importlib.util
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('approval_gate', ROOT / 'scripts/check-writing.py')
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)
MARKER = 'twfixtureprose20200101'


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def invoke(command, expected=None):
    result = subprocess.run(command, capture_output=True, text=True)
    log = result.stdout + result.stderr
    if expected is None:
        assert result.returncode == 0, log
    else:
        assert result.returncode != 0 and expected in log, log


def run(directory):
    source, public = directory / 'site', directory / 'public'
    shutil.copytree(ROOT, source, ignore=shutil.ignore_patterns(
        '.git', 'node_modules', 'public', 'resources', '.hugo_build.lock', 'qa-output', '__pycache__'))
    posts = source / 'content/posts'
    approvals = source / 'data/writing_approvals.json'
    # Start the synthetic cases from the historical article and root catalogs.
    # The real release corpus goes through the separate production source and build checks.
    for section in (posts, source / 'content/series'):
        for bundle in section.iterdir():
            if bundle.is_dir():
                shutil.rmtree(bundle)
    directory_files = {
        path: digest for path, digest in gate.load(approvals)['directory_files'].items()
        if (source / 'content' / path).is_file()
    }
    claims_path = source / 'docs/portfolio-g2-1/evidence-register.json'
    media_path = source / 'data/media.json'
    datasets_path = source / 'data/datasets.json'
    register, media, datasets = gate.load(claims_path), gate.load(media_path), gate.load(datasets_path)
    ids = ['FIXTURE-WRITING-ONE', 'FIXTURE-WRITING-TWO']
    claim = copy.deepcopy(register['claims'][0])
    claim.update(claim_id=ids[0], candidate_page='/posts/writing-gate-example/',
                 claim_en='Synthetic writing fixture.', claim_zh='合成写作验证。',
                 public_url='https://example.com/writing-test', pinned_ref='1' * 40,
                 decision='PUBLIC', permission_status='PUBLIC', source_kind='synthetic fixture')
    one = copy.deepcopy(claim)
    claim.update(claim_id=ids[1], pinned_ref='sha256:' + '2' * 64)
    register['claims'].extend([one, claim])
    write_json(claims_path, register)
    registered_media = 'retail-0811-ep001-front'
    registered_dataset = 'retail-collection'
    media_claim = media[registered_media]['claim_ids'][0]
    dataset_claim = datasets[registered_dataset]['claim_ids'][0]
    bound_ids = [*ids, media_claim, dataset_claim]
    baseline_claims = {claim['claim_id']: claim for claim in register['claims']}

    def pair(number, *, locale_override=None, english=None, fragment='', series_order=None):
        slug = {1: 'writing-gate-example', 2: 'writing-gate-another'}.get(number, f'writing-gate-{number}')
        key = f'tw-{970 + number}'
        bundle = posts / slug
        bundle.mkdir(exist_ok=True)
        binding = {
            'decision': 'PUBLIC', 'approved_by': 'JerichoCheng', 'approved_at': '2020-01-01',
            'reference': 'Synthetic temporary approval fixture', 'scope': 'Synthetic temporary test',
            'rights': 'Synthetic temporary test', 'slug': slug,
            'locales': {}, 'files': {}, 'claims': {cid: gate.digest_record(baseline_claims[cid]) for cid in bound_ids},
            'media': {registered_media: gate.digest_record(media[registered_media])},
            'datasets': {registered_dataset: gate.digest_record(datasets[registered_dataset])},
        }
        for locale in ('en', 'zh'):
            metadata = {
                'id': key, 'translationKey': key, 'approval_id': key, 'publication_status': 'approved',
                'title': 'Writing fixture' if locale == 'en' else '写作测试',
                'summary': 'Synthetic summary' if locale == 'en' else '合成摘要',
                'slug': slug, 'locale': locale, 'layout': 'writing', 'article_type': 'design-note',
                'topics': ['systems'], 'date': '2020-01-01', 'lastmod': '2020-01-02',
                'evidence_modes': ['implementation'], 'claim_ids': bound_ids, 'media_ids': [registered_media],
                'dataset_ids': [registered_dataset],
                'metrics': {'sample': 2}, 'series': ['synthetic-writing-order'],
                'series_order': series_order or number,
                'related_article_ids': ['tw-972' if number == 1 else 'tw-971'],
            }
            if locale == 'en':
                metadata.update(english or {})
                if locale_override:
                    metadata['locale'] = locale_override
            body = (json.dumps(metadata, ensure_ascii=False) + '\n\n## Provenance {#provenance}\n\n'
                    + MARKER + '\n\n{{< dataset-facts "retail-collection" >}}\n\n' + fragment + '\n')
            file = bundle / f'index.{locale}.md'
            file.write_text(body, encoding='utf-8')
            binding['locales'][locale] = gate.digest_bytes(file.read_bytes())
        return key, binding

    def save_articles(*pairs):
        write_json(approvals, {'schema': 1, 'directory_files': directory_files, 'articles': dict(pairs)})

    source_check = ['python3', str(ROOT / 'scripts/check-writing.py'), str(source)]
    build = ['hugo', '--source', str(source), '--destination', str(public), '--cleanDestinationDir']
    save_articles(pair(1), pair(2))
    invoke(source_check)
    invoke(build)
    for relative in ('posts/writing-gate-example/index.html', 'en/posts/writing-gate-example/index.html',
                     'en/topics/systems/index.html', 'en/series/synthetic-writing-order/index.html',
                     'en/posts/index.xml', 'en/index.json', 'en/archives/index.html',
                     'en/sitemap.xml'):
        page = (public / relative).read_text(encoding='utf-8')
        assert 'writing-gate-example' in page, relative
    for locale, prefix in (('en', 'en/'), ('zh', '')):
        page = (public / f'{prefix}posts/writing-gate-example/index.html').read_text(encoding='utf-8')
        schemas = [json.loads(block) for block in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', page, flags=re.S)]
        posting = next(schema for schema in schemas if schema['@type'] == 'BlogPosting')
        assert posting['inLanguage'] == locale
        assert posting['datePublished'].startswith('2020-01-01') and posting['dateModified'].startswith('2020-01-02')
        assert posting['author']['name'] and MARKER in posting['articleBody']
        assert 'rel="canonical"' in page and 'hreflang="en-US"' in page and 'hreflang="zh-CN"' in page
    print('Positive writing fixtures: bilingual articles, topic, series, RSS, search, archive, sitemap and SEO')
    save_articles(*(pair(number) for number in range(1, 13)))
    invoke(source_check)
    invoke(build)
    assert 'rel="prev"' in (public / 'en/posts/page/2/index.html').read_text()
    assert 'rel="next"' in (public / 'en/posts/index.html').read_text()
    print('Positive writing pagination fixture: twelve approved pairs')
    for number in range(3, 13):
        shutil.rmtree(posts / f'writing-gate-{number}')
    save_articles(pair(1), pair(2))
    positive = gate.load(approvals)
    for label, mutate, diagnostic in (
        ('no-owner', lambda e: e.pop('approved_by'), 'approval identity'),
        ('wrong-owner', lambda e: e.update(approved_by='Automation'), 'owner approval required'),
        ('blocked', lambda e: e.update(decision='BLOCKED'), 'no public approval'),
        ('missing-language', lambda e: e['locales'].pop('zh'), 'both locale digests'),
        ('unknown-claim', lambda e: e['claims'].update(UNKNOWN='0' * 64), 'unknown claim'),
        ('stale-claim', lambda e: e['claims'].update({ids[0]: '0' * 64}), 'record digest mismatch'),
        ('unbound-indirect-media', lambda e: e['claims'].pop(media_claim), 'indirect claims'),
        ('unbound-indirect-dataset', lambda e: e['claims'].pop(dataset_claim), 'indirect claims'),
        ('stale-dataset', lambda e: e['datasets'].update({registered_dataset: '0' * 64}), 'record digest mismatch'),
        ('stale-media', lambda e: e['media'].update({registered_media: '0' * 64}), 'record digest mismatch'),
        ('private-path', lambda e: e.update(reference='file:///home/synthetic/fixture'), 'private approval locator'),
        ('unsafe-companion', lambda e: e['files'].update({'figures/../hidden.json': '0' * 64}), 'unsafe companion path'),
        ('missing-companion', lambda e: e['files'].update({'figures/test.png': '0' * 64}), 'missing regular source'),
    ):
        version = copy.deepcopy(positive)
        mutate(version['articles']['tw-971'])
        write_json(approvals, version)
        invoke(source_check, diagnostic)
        print(f'Writing source negative passed: {label}')
    write_json(approvals, positive)
    save_articles(pair(1, fragment='<img src="/media/pick-place.svg" alt="Synthetic media reference">'), pair(2))
    invoke(source_check, 'raw media and active HTML')
    save_articles(pair(1), pair(2))
    print('Writing source negative passed: raw HTML media bypass')
    for field in ('permission_status', 'decision'):
        changed = copy.deepcopy(register)
        changed['claims'][-1].pop(field)
        write_json(claims_path, changed)
        invoke(source_check, 'unapproved claim')
        print(f'Writing source negative passed: absent claim {field}')
    write_json(claims_path, register)
    for field, value in (('permission_status', 'OWNER_APPROVAL_PENDING'), ('rights', 'Changed terms')):
        changed_media = copy.deepcopy(media)
        changed_media[registered_media][field] = value
        write_json(media_path, changed_media)
        invoke(source_check, 'unapproved media' if field == 'permission_status' else 'record digest mismatch')
        print(f'Writing source negative passed: media {field}')
    write_json(media_path, media)
    revised = copy.deepcopy(register)
    next(row for row in revised['claims'] if row['claim_id'] == media_claim)['claim_en'] = 'Changed indirect claim.'
    write_json(claims_path, revised)
    invoke(source_check, 'record digest mismatch')
    write_json(claims_path, register)
    print('Writing source negative passed: changed indirect claim')
    revised = copy.deepcopy(datasets)
    revised[registered_dataset]['en']['facts'][0][1] = 'Changed dataset fact.'
    write_json(datasets_path, revised)
    invoke(source_check, 'record digest mismatch')
    write_json(datasets_path, datasets)
    print('Writing source negative passed: changed live dataset fact')
    media_track = source / 'static' / media[registered_media]['tracks']['en'].lstrip('/')
    track_contents = media_track.read_bytes()
    media_track.write_bytes(track_contents + b'\nChanged after approval.')
    invoke(['python3', str(ROOT / 'scripts/check-media.py'), str(source)], 'companion')
    media_track.write_bytes(track_contents)
    print('Writing media negative passed: existing companion gate rejects changed captions')
    bad_source = posts / 'writing-gate-example/index.en.md'
    good = bad_source.read_bytes()
    bad_source.write_bytes(good + b'\nChanged after approval.')
    invoke(source_check, 'approved source digest mismatch')
    bad_source.write_bytes(good)
    print('Writing source negative passed: changed body')
    private = posts / 'private-fixture.data'
    private.write_text(MARKER)
    invoke(source_check, 'Unapproved or missing writing files')
    private.unlink()
    print('Writing source negative passed: extra private file')
    private_topic = source / 'content/topics/private-fixture.en.md'
    private_topic.write_text(MARKER)
    invoke(source_check, 'Unreviewed or missing topic/series source files')
    private_topic.unlink()
    print('Writing source negative passed: extra private topic')
    topic = source / 'content/topics/systems.en.md'
    good_topic = topic.read_bytes()
    topic.write_bytes(good_topic + b'\nUnreviewed topic prose.')
    invoke(source_check, 'approved source digest mismatch')
    topic.write_bytes(good_topic)
    print('Writing source negative passed: changed topic prose')
    save_articles(pair(1, fragment='Private path: /home/synthetic/fixture.'), pair(2))
    invoke(source_check, 'private locator')
    print('Writing source negative passed: private source locator')

    for label, options, diagnostic in (
        ('locale', {'locale_override': 'zh'}, 'invalid writing locale, layout or identity'),
        ('duplicate-id', {'english': {'id': 'tw-972'}}, 'duplicate writing ID'),
        ('translation-claims', {'english': {'claim_ids': ids[:1]}}, 'claim_ids differs'),
        ('route-override', {'english': {'url': '/writing-route-fixture/'}}, 'unapproved writing route'),
        ('cover-override', {'english': {'cover': {'image': '/media/pick-place.svg'}}}, 'must use the declared article resources'),
        ('canonical-override', {'english': {'canonicalURL': 'https://example.com/fixture'}}, 'unapproved writing route'),
        ('translation-metrics', {'english': {'metrics': {'sample': 3}}}, 'translated writing field metrics differs'),
        ('publication-date-parity', {'english': {'date': '2019-01-01'}}, 'translated publication date differs'),
        ('duplicate-series-order', {'series_order': 2}, 'duplicate writing series order'),
        ('draft', {'english': {'draft': True}}, 'requires one public writing translation'),
        ('future', {'english': {'publishDate': '2999-01-01'}}, 'requires one public writing translation'),
        ('expired', {'english': {'expiryDate': '2024-01-01'}}, 'requires one public writing translation'),
        ('unbound-dataset-shortcode', {'fragment': '{{< dataset-facts "piper-reference" >}}'}, 'undeclared writing dataset'),
        ('unbound-live-diagram', {'fragment': '{{< milestones >}}'}, 'reviewed fixed figure'),
        ('unbound-shortcode', {'fragment': '{{< evidence-media "studio-overview" >}}'}, 'undeclared writing media'),
    ):
        save_articles(pair(1, **options), pair(2))
        invoke(source_check)
        invoke(build, diagnostic)
        print(f'Writing Hugo negative passed: {label}')
    folder = source / 'content/series/unpublished-series-fixture'
    folder.mkdir(parents=True)
    (folder / '_index.en.md').write_text('---\ntitle: Private series fixture\n---\n\n' + MARKER)
    save_articles(pair(1), pair(2))
    invoke(source_check, 'Unreviewed or missing topic/series source files')
    print('Writing source negative passed: extra private series file')
    invoke(build, 'needs at least two approved writing members')
    shutil.rmtree(folder)
    print('Writing Hugo negative passed: private or sparse series metadata')
    # An unregistered draft/future/expired file is rejected before production.
    # An isolated Hugo build also leaves these out of all rendered surfaces.
    pair(1, english={'draft': True})
    pair(2, english={'publishDate': '2999-01-01'})
    for i, path in enumerate((posts / 'writing-gate-example/index.zh.md', posts / 'writing-gate-another/index.zh.md')):
        metadata, body = path.read_text().split('\n', 1)
        props = json.loads(metadata)
        props.update({'expiryDate': '2024-01-01'} if i == 0 else {'draft': True})
        path.write_text(json.dumps(props) + '\n' + body)
    save_articles()
    invoke(source_check, 'Unapproved or missing writing files')
    invoke(build)
    for path in public.rglob('*'):
        if path.is_file() and path.suffix in {'.html', '.xml', '.json'}:
            rendered = path.read_text(encoding='utf-8')
            assert MARKER not in rendered and 'writing-gate-example' not in rendered and 'writing-gate-another' not in rendered, path
    print('Writing output negative passed: no blocked content in HTML, search, feeds, sitemap or taxonomies')
    invoke(build + ['--buildDrafts', '--buildFuture', '--buildExpired'], 'no public writing approval')
    print('Writing Hugo negative passed: preview flags cannot enable unapproved content')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='writing-fixture-') as tmp:
        run(Path(tmp))
