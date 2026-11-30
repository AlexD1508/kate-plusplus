#!/usr/bin/env bash
# Every top-level folder the code reads (REPO / "folder/...") must be copied by the AUR package,
# or a packaged install fails where a git checkout works.
set -euo pipefail
cd "$(dirname "$0")/.."
read -ra shipped <<<"$(grep -oP '^\s*cp -r \K[^"]+' packaging/aur/PKGBUILD)"
missing=0
while read -r dir; do
    [[ $dir == .git ]] && continue          # `update` checks for a git checkout; packages have none
    found=0
    for s in "${shipped[@]}"; do [[ $s == "$dir" ]] && found=1; done   # exact names only
    if [[ $found == 0 ]]; then
        printf '  \033[31m✗\033[0m %s is used by the code but not copied by packaging/aur/PKGBUILD\n' "$dir"
        missing=1
    fi
done < <(grep -ohP 'REPO / "\K[^"/]+' lib/kpp/*.py | sort -u)
[[ $missing == 0 ]] && printf '  \033[32m✓\033[0m the AUR package ships every folder the code uses\n'
exit "$missing"
