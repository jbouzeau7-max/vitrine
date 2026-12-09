#!/usr/bin/env python3
"""Validate the public SideStore/AltStore source manifest."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
data = json.loads((root / "apps.json").read_text())
assert data["name"] == "Vitrine"
assert data["identifier"] == "com.jbouzeau7-max.vitrine.source"
assert data["sourceURL"] == "https://cdn.jsdelivr.net/gh/jbouzeau7-max/vitrine@main/apps.json"
assert isinstance(data["apps"], list)
print("SideStore source manifest: valid JSON and stable raw URL PASS")
