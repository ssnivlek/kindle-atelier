"""Demonstration only: path policy, not DRM detection or a full indexer."""
from pathlib import PurePosixPath
READABLE_CANDIDATES = {".epub", ".pdf", ".cbz", ".cbr", ".fb2", ".djvu", ".txt"}
EXCLUDED_PARTS = {"koreader", "extensions", "screensavers", "screenshots", "mrpackages", "zenpm"}

def candidate(path: str) -> bool:
    parts = PurePosixPath(path).parts
    if any(part.lower() in EXCLUDED_PARTS or part.lower().endswith(".sdr") for part in parts):
        return False
    return PurePosixPath(path).suffix.lower() in READABLE_CANDIDATES

if __name__ == "__main__":
    assert candidate("/mnt/us/documents/Example.epub")
    assert not candidate("/mnt/us/screensavers/Example.png")
    assert not candidate("/mnt/us/koreader/manual.txt")
    assert not candidate("/mnt/us/documents/Example.sdr/notes.txt")
    assert not candidate("/mnt/us/documents/Example.kfx")
    print("Path policy examples: PASS (content compatibility still needs verification)")
