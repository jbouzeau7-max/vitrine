#!/usr/bin/env python3
"""Keep the public repository directory wired and complete."""
from pathlib import Path

root = Path(__file__).resolve().parents[2]
page = (root / "tweak/Sources/App/About/Repositories.m").read_text()
about = (root / "tweak/Sources/App/About/AboutSettings.m").read_text()
header = (root / "tweak/Sources/App/About/About.h").read_text()

entries = {
    "Alan's Gigantic Repo": "https://fastsign.dev/repo.json",
    "Ksign Repository": "https://github.com/Nyasami/Ksign",
    "LiveContainer": "https://github.com/LiveContainer/LiveContainer",
    "SideStore Team Picks": "https://community-apps.sidestore.io/sidecommunity.json",
    "Unbound App Repo": "https://repo.unbound.rip/app-repo.json",
    "crystall1ne.dev": "https://alt.crystall1ne.dev",
}
for name, url in entries.items():
    assert name in page, f"missing repository: {name}"
    assert url in page, f"missing URL for {name}"
    assert page.count(url) == 1, f"duplicate URL: {url}"

assert "UIViewController *SGRepositoriesPage(void)" in header
assert "SGRepositoriesPage()" in about
assert "page.tiles = YES" in page
print("Repositories directory: six entries, URLs and About navigation PASS")
