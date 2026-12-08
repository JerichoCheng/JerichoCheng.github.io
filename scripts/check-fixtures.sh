#!/usr/bin/env bash
set -euo pipefail

fixture=${1:-$(mktemp -d)}
if [[ $# == 0 ]]; then
  trap 'rm -rf "$fixture"' EXIT
fi

root="$fixture/site"
build="$fixture/public"
mkdir -p "$root"
cp -R archetypes assets content data i18n layouts static themes hugo.yaml "$root/"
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
