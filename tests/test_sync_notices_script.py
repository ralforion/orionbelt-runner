# SPDX-FileCopyrightText: RALFORION d.o.o.
#
# SPDX-License-Identifier: BUSL-1.1

"""`scripts/sync_notices_script.py`: what a sync may and may not carry across repos.

The siblings that vendor `third_party_notices.py` are not all under this repo's
licence (orionbelt-semantic-layer-mcp is Apache-2.0), so the SPDX header must stay
with each copy while the shared half moves. Loaded by path, like the notices
script in test_license_policy.py, because it is tooling rather than package code.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "sync_notices_script.py"
_spec = importlib.util.spec_from_file_location("sync_notices_script", _SCRIPT)
assert _spec is not None and _spec.loader is not None
sync = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sync)

# Fenced so that reuse reads these as fixtures, not as this file's licence.
# REUSE-IgnoreStart
BUSL = "\n# SPDX-FileCopyrightText: RALFORION d.o.o.\n#\n# SPDX-License-Identifier: BUSL-1.1\n\n"
APACHE = (
    "\n# SPDX-FileCopyrightText: RALFORION d.o.o.\n#\n# SPDX-License-Identifier: Apache-2.0\n\n"
)
# REUSE-IgnoreEnd


def _copy(header: str, *, config: str = "X = 1\n", shared: str = "def f():\n    return 1\n") -> str:
    """A vendored copy, laid out the way the real script is."""
    return (
        "#!/usr/bin/env python\n"
        + header
        + '"""Doc."""\n\n'
        + sync.RULE
        + sync.OPEN_BANNER
        + sync.RULE
        + "\n"
        + config
        + "\n\n"
        + sync.RULE
        + sync.CLOSE_BANNER
        + " — everything below is shared\n"
        + sync.RULE
        + shared
    )


@pytest.mark.parametrize("sibling_header", ["", APACHE, BUSL])
def test_a_sync_keeps_the_siblings_own_header(sibling_header: str) -> None:
    source = _copy(BUSL, shared="def f():\n    return 2\n")
    current = _copy(sibling_header, config="X = 'theirs'\n")

    updated = sync.resync(source, current, "sibling")

    assert updated == _copy(
        sibling_header, config="X = 'theirs'\n", shared="def f():\n    return 2\n"
    )


def test_a_header_alone_is_not_drift() -> None:
    """An unannotated sibling that matches ours apart from the header is up to date."""
    current = _copy("")
    assert sync.resync(_copy(BUSL), current, "sibling") == current


def test_comments_without_an_spdx_tag_stay_shared() -> None:
    """Only a licence header is per-repo; any other leading comment still syncs."""
    source = _copy("# shared note, new wording\n")
    current = _copy("# shared note\n")
    assert sync.resync(source, current, "sibling") == source


def test_this_repos_copy_has_a_header_the_sync_recognises() -> None:
    """The real file's header must be the per-repo kind, or a sync would carry it."""
    real = (_SCRIPT.parent / "third_party_notices.py").read_text(encoding="utf-8")
    head, _, _ = sync.split(real, "this repo's copy")
    shebang, header, body = sync.split_header(head)

    assert shebang == "#!/usr/bin/env python\n"
    assert sync.SPDX_TAG in header
    assert body.startswith('"""')
