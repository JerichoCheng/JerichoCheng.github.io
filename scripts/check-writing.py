#!/usr/bin/env python3
"""Check exact approved writing sources before any public build."""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath

LEGACY = {
    'ros2-arm-overview.zh.md': '6c0589bd13e45f9c0b079cb467d13295fb9eb8553e6d3812876d33d54288267c',
    '_index.en.md': '1f8110fbf015ed71b5fdccd06f4fc0ea37954e23774a147df74f17da85e5436a',
    '_index.zh.md': '6bfa6c6eefed095a022fac99cb0a438673d010220d4ed8d83baaf0feb57df6d1',
}
PUBLIC = {'PUBLIC', 'PUBLIC_LIMITED'}
HEX = re.compile(r'[0-9a-f]{64}')
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
PIN = re.compile(r'(?:[a-f0-9]{40}|sha256:[a-f0-9]{64})')
RAW_EMBED = re.compile(
    r'<(?:img|picture|video|source|track|audio|iframe|embed|object|svg|image|script|link|style)(?=[\s/>])',
    re.I,
)
PRIVATE = re.compile(
    r'(?:file://|/(?:home|tmp|run/user|var/tmp)/|(?:10|127)\.\d{1,3}\.\d{1,3}\.\d{1,3}|'
    r'192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|'
    r'-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:password|access_token|private_key)\s*[:=]\s*\S+)',
    re.I,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate JSON key: {key}')
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_object)


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


def digest_record(record):
    return digest_bytes(json.dumps(record, ensure_ascii=False, sort_keys=True,
                                   separators=(',', ':')).encode('utf-8'))


def compare_record(key, sha, actual):
    require(isinstance(sha, str) and HEX.fullmatch(sha), f'{key}: invalid digest')
    require(digest_record(actual) == sha, f'{key}: approved record digest mismatch')


def compare_file(root, path, sha):
    file = root / path
    require(isinstance(sha, str) and HEX.fullmatch(sha), f'{path}: invalid digest')
    require(file.is_file() and not file.is_symlink(), f'{path}: missing regular source')
    content = file.read_bytes()
    require(digest_bytes(content) == sha, f'{path}: approved source digest mismatch')
    if file.suffix in {'.md', '.svg', '.vtt', '.txt', '.csv', '.json'}:
        text = content.decode('utf-8')
        require(not PRIVATE.search(text), f'{path}: private locator')
        if file.suffix == '.md':
            require(not RAW_EMBED.search(text), f'{path}: raw media and active HTML require a reviewed resource')


def source_paths(directory):
    require(directory.is_dir() and not directory.is_symlink(), f'{directory.name}: expected a real directory')
    files = set()
    for path in directory.rglob('*'):
        require(not path.is_symlink(), f'{directory.name}: symlink in writing sources')
        if path.is_file():
            files.add(path.relative_to(directory).as_posix())
    return files


def check_directories(content, files):
    permitted = r'(?:topics/(?:_index|learning|manipulation|reproducibility|simulation|systems)|'
    permitted += r'series/(?:_index|[a-z0-9]+(?:-[a-z0-9]+)*/_index))\.(?:en|zh)\.md'
    actual = {
        f'{section}/{relative}'
        for section in ('topics', 'series')
        for relative in source_paths(content / section)
    }
    require(actual == set(files), 'Unreviewed or missing topic/series source files')
    for path, sha in files.items():
        require(re.fullmatch(permitted, path), 'unsupported topic/series source path')
        compare_file(content, path, sha)


def check(root):
    approval = load(root / 'data/writing_approvals.json')
    require(approval['schema'] == 1, 'unsupported writing approvals schema')
    register = load(root / 'docs/portfolio-g2-1/evidence-register.json')['claims']
    claims = {claim['claim_id']: claim for claim in register}
    require(len(claims) == len(register), 'duplicate claim ID')
    evidence_assets = {
        'media': (load(root / 'data/media.json'), {'PUBLIC_APPROVED', 'PUBLIC_LIMITED'}),
        'datasets': (load(root / 'data/datasets.json'), {'METADATA_ONLY'}),
    }
    content = root / 'content'
    require(not content.is_symlink(), 'content must be a real directory')
    check_directories(content, approval['directory_files'])
    posts = content / 'posts'
    actual = source_paths(posts)
    expected = set(LEGACY)
    for key, entry in approval['articles'].items():
        require(re.fullmatch(r'tw-\d{3,}', key), f'{key}: invalid article ID')
        require(entry.get('decision') == 'PUBLIC', f'{key}: article has no public approval')
        require(all(isinstance(entry.get(k), str) and entry[k].strip()
                    for k in ('approved_by', 'approved_at', 'reference', 'scope', 'rights')),
                f'{key}: approval identity, date, reference, scope and rights required')
        require(entry['approved_by'].casefold() == 'jerichocheng', f'{key}: owner approval required')
        require(date.fromisoformat(entry['approved_at']) <= date.today(), f'{key}: future approval')
        require(not PRIVATE.search(json.dumps(entry, ensure_ascii=False)), f'{key}: private approval locator')
        slug = entry['slug']
        require(isinstance(slug, str) and SLUG.fullmatch(slug), f'{key}: invalid slug')
        require(set(entry['locales']) == {'zh', 'en'}, f'{key}: both locale digests required')
        companions = entry['files']
        files = {f'{slug}/index.{locale}.md': sha for locale, sha in entry['locales'].items()}
        for relative, sha in companions.items():
            path = PurePosixPath(relative)
            require(path.parts and path.as_posix() == relative and not path.is_absolute()
                    and len(path.parts) >= 2 and '..' not in path.parts and '\\' not in relative
                    and not any(part.startswith('.') for part in path.parts)
                    and path.parts[0] in {'figures', 'attachments'}
                    and path.suffix in {'.svg', '.png', '.webp', '.jpg', '.txt', '.csv', '.json'},
                    f'{key}: unsupported or unsafe companion path')
            files[f'{slug}/{relative}'] = sha
        for path, sha in files.items():
            require(path not in expected, f'{key}: duplicate source path')
            expected.add(path)
            compare_file(posts, path, sha)
        require(entry['claims'], f'{key}: no approved claims')
        for claim_id, sha in entry['claims'].items():
            claim = claims.get(claim_id)
            require(claim is not None, f'{key}: unknown claim {claim_id}')
            require(all(claim.get(field) in PUBLIC for field in ('permission_status', 'decision')),
                    f'{key}: unapproved claim {claim_id}')
            require(PIN.fullmatch(claim.get('pinned_ref', '')), f'{key}: claim {claim_id} needs immutable evidence')
            require(not PRIVATE.search(json.dumps(claim, ensure_ascii=False)), f'{key}: private claim locator')
            compare_record(claim_id, sha, claim)
        for category, (assets, statuses) in evidence_assets.items():
            for asset_id, sha in entry[category].items():
                asset = assets.get(asset_id)
                require(asset is not None, f'{key}: unknown {category} {asset_id}')
                require(asset.get('permission_status') in statuses, f'{key}: unapproved {category} {asset_id}')
                require(set(asset['claim_ids']) <= set(entry['claims']),
                        f'{key}: indirect claims for {asset_id} need writing approval')
                compare_record(asset_id, sha, asset)
    require(actual == expected, f'Unapproved or missing writing files: {", ".join(sorted(actual ^ expected))}')
    for path, sha in LEGACY.items():
        require(digest_bytes((posts / path).read_bytes()) == sha, f'{path}: inherited source changed')
    print(f'Writing approvals passed: {len(approval["articles"])} approved pairs, {len(actual)} post source files, {len(approval["directory_files"])} directory source files')


if __name__ == '__main__':
    try:
        check(Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve())
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f'Writing approval rejected: {error}')
