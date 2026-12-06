# Copyright © 2026 Amine Elouali. All rights reserved.
"""Native launcher with a bounded, benign packaged GUI smoke test."""
import sys
import tempfile
from pathlib import Path
from nexus.gui import Studio, main
from nexus.analyzer import inspect

def smoke(marker):
    with tempfile.TemporaryDirectory() as d:
        fixture = Path(d) / "fixture.run"
        fixture.write_text("#!/bin/sh\necho nexus_fixture\n", encoding="utf-8")
        app = Studio()
        try:
            app.update()
            app.loaded(str(fixture), inspect(fixture))
            app.update()
            if "nexus_fixture" not in app.views["Strings"].get("1.0", "end"):
                raise RuntimeError("Packaged analysis smoke test failed")
        finally:
            app.close()
    Path(marker).write_text("PASS\n", encoding="ascii")

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--smoke-test":
        smoke(sys.argv[2])
    else:
        main()
