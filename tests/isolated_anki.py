#!/usr/bin/env python3
"""Run a separate, windowless Anki for testing, with its own empty collection.

Usage: python tests/isolated_anki.py FOLDER

FOLDER holds the test profile and add-ons. Your own Anki isn't touched and can
stay open, unless it runs AnkiConnect too: both use the same port.
See tests/README.md for the setup.
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import anki.lang
import aqt
from aqt.profiles import ProfileManager

PROFILE = "Skill test"


def main(folder):
    base = Path(folder).resolve()
    base.mkdir(parents=True, exist_ok=True)
    anki.lang.set_lang("en_US")
    profiles = ProfileManager(base)
    profiles.setupMeta()
    profiles.meta.update(defaultLang="en_US", firstRun=False)
    if PROFILE not in profiles.profiles():
        profiles.create(PROFILE)
    profiles.load(PROFILE)
    profiles.save()
    profiles.db.close()
    # A separate key stops Anki from handing over to a copy that is already open.
    aqt.AnkiApp.KEY = f"anki-skill-test-{os.getpid()}"
    sys.argv = ["anki", "-b", str(base), "-p", PROFILE]
    aqt.run()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
