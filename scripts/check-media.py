#!/usr/bin/env python3
"""Validate public media provenance and the exact reviewed rendition bundle (stdlib only)."""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
MODES = {'hardware_teleoperation', 'hardware_observation', 'hardware_trajectory_record',
         'simulation_replay', 'simulation_policy_evaluation', 'mock_ui', 'ui_screenshot',
         'offline_data_analysis', 'conceptual_diagram'}
KINDS = {'photograph', 'screenshot', 'chart', 'video'}
# Exact previously public assets at the inherited main; additions require a reviewed record.
LEGACY_BUNDLE = '519727786a41edb90df2628144b99ba34324f3492add5d654a87b39fb78cf17e'
BASELINE_FILES = {'/favicon.svg': 'd5e33f371ca709750d15ce4c997b33a92c80148f2e3a8810ce03a95674249366', '/media/jericho-cheng-portrait.webp': 'e0e7625d14e511d325749d53e8a803622c5aa988b686a686d85860050f66eb5a', '/media/pick-place.svg': 'c3a8dd7517cc165a2c66c01e7c023ec11459e12282e5bc1778027a2680ce2aeb', '/media/projects/armpi/first-grasp.webp': '3e45b33ec45d8c3a3b0edc10371897beaa0789201b721bb49b54acf1de6c0180', '/media/projects/armpi/LICENSE.txt': 'f56ca011188e614bd8187f737765df5e5cee587b23728993457aca49efbf5632'}
PRIVATE = re.compile(r'/home/|/tmp/|/dev/|192\.168\.|10\.\d+\.\d+\.\d+|'
                     r'172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+|'
                     r'(?:password|passwd|access_token|private_key)\s*[=:]', re.I)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bundle_digest(media):
    """The review scope binds captions, mode, sources, and every hosted companion file."""
    scope = {k: v for k, v in media.items() if k not in ('approval', 'permission_status')}
    return hashlib.sha256(json.dumps(scope, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def validate(root=ROOT):
    media = json.loads((root / 'data/media.json').read_text())
    claims = {c['claim_id']: c for c in json.loads((root / 'docs/portfolio-g2-1/evidence-register.json').read_text())['claims']}
    errors, registered = [], set(BASELINE_FILES)
    for key, m in media.items():
        try:
            assert key == m['media_id'], 'media id mismatch'
            assert m['kind'] in KINDS, 'unknown kind'
            assert isinstance(m.get('claim_ids'), list) and m['claim_ids'], 'missing claim references'
            for cid in m['claim_ids']:
                assert cid in claims, 'unknown indirect claim'
                assert all(claims[cid][k] in ('PUBLIC', 'PUBLIC_LIMITED') for k in ('decision', 'permission_status')), 'unapproved indirect claim'
            assert not PRIVATE.search(json.dumps(m, ensure_ascii=False)), 'private locator'
            assert str(m['source_url']).startswith('https://'), 'source must use https'
            assert m['width'] > 0 and m['height'] > 0, 'invalid dimensions'
            if key == 'armpi-first-grasp':
                # Grandfather only the exact inherited record; its key is not an authorization bypass.
                assert bundle_digest(m) == LEGACY_BUNDLE, 'legacy review bundle changed'
                assert m['permission_status'] == 'PUBLIC_LIMITED', 'legacy permission changed'
                assert m['mode'] == 'hardware-execution', 'legacy mode changed'
            else:
                assert m['mode'] in MODES, 'unknown mode'
                assert m['permission_status'] == 'PUBLIC_APPROVED', 'unapproved media'
                a = m['approval']
                assert all(a.get(k) for k in ('reference', 'date', 'scope')), 'missing version approval'
                assert a['asset_sha256'] == m['derived_sha256'], 'approval asset mismatch'
                assert a['bundle_sha256'] == bundle_digest(m), 'approval bundle mismatch'
                assert m['rights'] and m['approved_scope'] and m['processing'], 'missing rights/processing'
                assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', m['date']), 'invalid date'
                assert re.fullmatch(r'[a-f0-9]{64}', m['original_sha256']), 'missing source hash'
            paths = [m['path'], m['license_url']]
            if m['kind'] == 'video':
                assert m['path'].endswith('.mp4'), 'video must be mp4'
                paths += [m['poster'], m['tracks']['en'], m['tracks']['zh']]

            if m['kind'] == 'chart':
                assert m['path'].endswith('.svg'), 'chart must be svg'
                paths.append(m['fallback'])
            for lang in ('en', 'zh'):
                t = m[lang]
                assert all(t.get(k) for k in ('alt', 'caption', 'source_label')), 'missing locale caption'
                if m['kind'] == 'video':
                    assert all(t.get(k) for k in ('transcript', 'transcript_label', 'download_label')), 'missing video text'
                if m['kind'] in ('chart', 'screenshot'):
                    assert t.get('full_size_label'), 'missing full size label'
                if m['kind'] == 'chart':
                    table = t['table']
                    assert table['caption'] and table['headers'] and table['rows'], 'missing chart table'
                    assert all(len(r) == len(table['headers']) for r in table['rows']), 'ragged chart table'
            registered.update(paths)
            for path in paths:
                assert path.startswith('/media/') and '..' not in path and '?' not in path, 'unsafe media path'
                f = root / 'static' / path.lstrip('/')
                assert f.is_file(), 'missing asset'
                limit = 8 * 1024**2 if f.suffix == '.mp4' else 1024**2
                if path == m.get('poster'): limit = 200 * 1024
                if m['kind'] == 'screenshot' and path == m['path']: limit = 300 * 1024
                if m['kind'] == 'chart' and path == m['path']: limit = 150 * 1024
                assert f.stat().st_size <= limit, 'asset budget exceeded'
                if path.endswith('.vtt'):
                    assert f.read_text().startswith('WEBVTT'), 'invalid caption file'
                if key != 'armpi-first-grasp':
                    assert m['file_sha256'][path] == digest(f), 'companion hash mismatch'
            assert digest(root / 'static' / m['path'].lstrip('/')) == m['derived_sha256'], 'asset hash mismatch'
        except (AssertionError, KeyError, TypeError, ValueError) as e:
            errors.append(f'{key}: {e}')
    for path, expected in BASELINE_FILES.items():
        f = root / 'static' / path.lstrip('/')
        if not f.is_file() or digest(f) != expected:
            errors.append('Inherited media changed without review: ' + path)
    for path in (root / 'static').rglob('*'):
        if (path.is_file() and path.suffix.lower() not in ('.js', '.css')
                and '/' + path.relative_to(root / 'static').as_posix() not in registered):
            errors.append('Unregistered public media file: ' + path.name)
    for error in errors:
        print(error, file=sys.stderr)
    print(f'{len(media)} public media records; {len(errors)} errors')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(validate())
