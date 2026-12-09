#!/usr/bin/env python3
"""Validate the public SideStore/AltStore source manifest."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
for filename in ("apps.json", "repo.json"):
    data = json.loads((root / filename).read_text())
    assert data["name"] == "Vitrine Repository"
    assert data["identifier"] == "com.jbouzeau7-max.vitrine-repo"
    assert data["description"] and data["website"].startswith("https://github.com/")
    assert data["iconURL"].endswith("/docs/icon.png")
    assert data["tintColor"] == "8A2BE2"
    assert isinstance(data["apps"], list)
print("KSign source manifests: valid JSON, metadata and app lists PASS")
