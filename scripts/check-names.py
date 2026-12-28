#!/usr/bin/env python3
"""Keep projects out of the checks (CONTRIBUTING rule 8). Used by CI.

  python3 scripts/check-names.py          exit 1 if a check file promotes or names a project

Finds links to hosts that aren't on the list below and phrases such as "my game".
It can't recognize a bare project name in plain text: the reviewer looks for those.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Official sources only (platform docs, stores' policy pages, laws). Never add a product, studio, blog or repo.
OFFICIAL = {
    "developer.apple.com", "www.apple.com", "support.google.com", "developer.android.com",
    "android-developers.googleblog.com", "eur-lex.europa.eu", "www.gesetze-im-internet.de",
    "legis.la.gov", "leginfo.legislature.ca.gov", "le.utah.gov", "capitol.texas.gov", "alaleg.gov",
    "www.mevzuat.gov.tr", "www.resmigazete.gov.tr", "www.kvkk.gov.tr", "ticaret.gov.tr",
    "docs.godotengine.org", "docs.unity3d.com", "docs.unity.com", "docs.flutter.dev", "capacitorjs.com",
}
# GitHub accounts of the platforms and payment providers the checks are about.
OFFICIAL_GITHUB = {"paytr", "iyzico", "stripe", "godotengine"}
# Made-up hosts used inside test steps.
SAMPLE = re.compile(r"(^|\.)(example|notexample)(\.|$)|^localhost$|^[\d.]+$|^(your\.domain|www\.merchant\.com|user|app)$", re.I)
LINK = re.compile(r"https?://([A-Za-z0-9.-]+)|\b((?:play\.google\.com/store/apps|apps\.apple\.com|testflight\.apple\.com|store\.steampowered\.com|[\w-]+\.itch\.io|github\.com)/\S*)", re.I)
OWN = re.compile(
    r"\b(?:my|our)\s+(?:\w+\s+)?(?:apps?|games?|projects?|sites?|websites?|products?|company|startup|studio|clients?|repos?)\b"
    r"|\b(?:benim|bizim)\s+(?:\w+\s+)?(?:oyun|uygulama|proje|site|ürün|şirket)\w*",
    re.I,
)


def problems(text):
    for n, line in enumerate(text.splitlines(), 1):
        for m in LINK.finditer(line):
            host = (m.group(1) or m.group(2)).rstrip(".,;:)`>")
            owner = re.match(r"https?://github\.com/([\w-]+)|github\.com/([\w-]+)", line[m.start():], re.I)
            if owner and (owner.group(1) or owner.group(2)).lower() in OFFICIAL_GITHUB:
                continue
            if host.lower() not in OFFICIAL and not SAMPLE.search(host):
                yield n, f"link to {host}: only official sources, never a project, store page or repo"
        for m in OWN.finditer(line):
            yield n, f'"{m.group(0)}": describe the check for everyone, not one project'


def main():
    bad = 0
    for path in sorted(ROOT.glob("0[0-9]-*/**/*.md")):
        for n, why in problems(path.read_text()):
            print(f"{path.relative_to(ROOT)}:{n}: {why}")
            bad += 1
    if bad:
        print(f"\n{bad} problem(s). See CONTRIBUTING.md, rule 8.")
        return 1
    print("No project links or first-person mentions in the checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
