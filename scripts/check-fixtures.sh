#!/usr/bin/env bash
set -euo pipefail

fixture=${1:-$(mktemp -d)}
if [[ $# == 0 ]]; then
  trap 'rm -rf "$fixture"' EXIT
fi

root="$fixture/site"
build="$fixture/public"
mkdir -p "$root"
cp -R archetypes assets content data docs i18n layouts static themes hugo.yaml "$root/"
# These legacy template fixtures predate the writing gate. Its own fixture suite uses the real gate.
: > "$root/layouts/_partials/writing/check-public.html"
cat > "$root/content/posts/g2-regression-fixture.zh.md" <<'MARKDOWN'
---
title: G2 fixture
date: 2025-01-01
math: true
---

## Regression fixture

Inline math: $a^2+b^2=c^2$.

{{< series-links title="G2 series links fixture" >}}
Content of series links.
{{< /series-links >}}

{{< series-note text="G2 series note fixture" link="/posts/ros2-arm-overview/" linktext="Historical article" >}}

```cpp
int main() { return 0; }
```
MARKDOWN

for tag in draft future expired; do
  case "$tag" in
    draft) flags='draft: true' ;;
    future) flags='publishDate: 2099-01-01' ;;
    expired) flags='expiryDate: 2025-01-01' ;;
  esac
  cat > "$root/content/posts/g2-fixture-draft-do-not-publish-$tag.zh.md" <<MARKDOWN
---
title: G2 fixture flagged $tag
date: 2025-01-01
$flags
---

g2-fixture-draft-do-not-publish
MARKDOWN
done
hugo --source "$root" --minify --destination "$build"
python3 scripts/check-site.py "$build"
path="$build/posts/g2-regression-fixture/index.html"
grep -Fq 'G2 series links fixture' "$path"
grep -Fq 'G2 series note fixture' "$path"
grep -Fq 'class=highlight' "$path"
grep -Fq 'katex.min.js' "$path"
grep -Fq 'data-copy=' "$path"
echo 'Production fixture passed: series links/note, code highlighting and copy, opt-in KaTeX, drafts/future/expired exclusion.'

# Prove new evidence checks reject malformed additions, then restore each source.
python3 - "$root" "$build" <<'PY'
import json, subprocess, sys
from pathlib import Path
root,build=map(Path,sys.argv[1:])
project=root/'content/projects/studio.en.md'
media=root/'data/media.json'
register=root/'docs/portfolio-g2-1/evidence-register.json'
checks=[('unknown-claim',project,lambda s:s.replace('G21-STU-01','G21-UNKNOWN-CLAIM'), 'unknown claim'),
        ('wrong-locale',project,lambda s:s.replace('locale: en','locale: zh'), 'locale'),
        ('missing-media',media,lambda s:s.replace('/media/projects/armpi/first-grasp.webp','/media/projects/armpi/missing.webp'), 'missing asset')]
for name,path,mutate,expected in checks:
    original=path.read_text()
    try:
        path.write_text(mutate(original))
        p=subprocess.run(['hugo','--source',str(root),'--destination',str(build)],capture_output=True,text=True)
        assert p.returncode != 0, f'{name} incorrectly built'
        assert expected in p.stderr+p.stdout, f'{name} failed for an unrelated reason'
        print(f'Negative fixture rejected: {name}')
    finally:
        path.write_text(original)
PY

python3 - "$root" "$build" <<'PYFIX'
import json,subprocess,sys
from pathlib import Path
root,build=map(Path,sys.argv[1:]);reg=root/'docs/portfolio-g2-1/evidence-register.json';original=reg.read_text()
def rejected(name,needle):
 p=subprocess.run(['hugo','--source',str(root),'--destination',str(build)],capture_output=True,text=True)
 assert p.returncode and needle in p.stderr+p.stdout, name+' did not fail at expected gate'
 print('Negative fixture rejected: '+name)
for name,mutation,needle in [('unapproved-indirect-claim',lambda c:c.update(decision='OWNER_APPROVAL_REQUIRED',permission_status='OWNER_APPROVAL_REQUIRED'),'unapproved claim'),('incomplete-register-claim',lambda c:c.pop('claim_en'),'missing required field')]:
 try:
  d=json.loads(original);c=next(x for x in d['claims'] if x['claim_id']=='G21-MEDIA-01');mutation(c);reg.write_text(json.dumps(d));rejected(name,needle)
 finally:reg.write_text(original)
# A milestone-only reference cannot bypass publication permission either.
mil=root/'data/milestones.json';moriginal=mil.read_text()
try:
 d=json.loads(original);c=next(x for x in d['claims'] if x['claim_id']=='PX-09');c.update(decision='OWNER_APPROVAL_REQUIRED',permission_status='OWNER_APPROVAL_REQUIRED');reg.write_text(json.dumps(d))
 m=json.loads(moriginal);m['items'][0]['claim_ids']=['PX-09'];mil.write_text(json.dumps(m));rejected('unapproved-milestone-claim','unapproved claim')
finally:reg.write_text(original);mil.write_text(moriginal)
PYFIX
