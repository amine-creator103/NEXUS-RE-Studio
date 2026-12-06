# Copyright © 2026 Amine Elouali. All rights reserved.
from nexus.gui import Studio
from nexus.analyzer import inspect
from pathlib import Path
import tempfile
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'test.run'; p.write_text('#!/bin/sh\necho fixture\n')
    app=Studio(); app.update(); app.loaded(str(p),inspect(p)); app.update()
    assert 'installer' in app.views['Overview'].get('1.0','end')
    assert app.tree.get_children()
    assert 'echo fixture' in app.views['Strings'].get('1.0','end')
    app.close(); print('GUI smoke test passed')
