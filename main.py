#!/usr/bin/env python3
"""news-image-20261127 entrypoint (b6, Trio C numbers variant).

The entry image is rendered at build time by gen.py (PIL) into entry.png
next to this file. This program only copies that file into the output
directory the grader provides. Standard library only: the grader runs
with no third-party packages installed, so this file must not import
PIL, numpy, or anything outside the standard library.

Output path rule (proven by earlier runs): the destination must be
os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png').
Never write next to main.py (the grader's repo copy is read-only and
that raises PermissionError), never create the file with tempfile
(mkstemp makes mode 0600, which the scorer running as another user
cannot read), and never chmod the output directory or its parents
(the grader runs as user `nobody` and that raises PermissionError).
shutil.copyfile writes the destination directly with the default
readable mode, and we then set the file itself (not any directory)
to 0644 so every user can read it.

The copy is deterministic: same source bytes in, same bytes out, so
the program's two grader runs write identical files.
"""
import os
import shutil


def _source_path():
    """Absolute path of the entry image shipped in this repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    """Absolute path of the output file inside MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _read_source_bytes(path):
    """Read the shipped image fully so a truncated file fails loudly."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) == 0:
        raise ValueError("entry.png is empty")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    return data


def _copy_image(src, dst):
    """Copy src to dst with a plain, world-readable file mode.

    shutil.copyfile opens the destination itself (no mkstemp, no
    os.replace), so the written file keeps the process umask default
    mode instead of mkstemp's 0600. We then chmod only the file.
    """
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return dst


def _verify_copy(src, dst):
    """The destination must exist, be non-empty, and match the source."""
    if not os.path.isfile(dst):
        raise ValueError("output file was not written: " + dst)
    if os.path.getsize(dst) == 0:
        raise ValueError("output file is empty: " + dst)
    mode = os.stat(dst).st_mode & 0o777
    if mode & 0o444 == 0:
        raise ValueError("output file is not readable: " + dst)
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            raise ValueError("output bytes differ from entry.png")
    return True


def main():
    src = _source_path()
    dst = _dest_path()
    _read_source_bytes(src)
    _copy_image(src, dst)
    _verify_copy(src, dst)
    print("wrote " + dst + " (" + str(os.path.getsize(dst)) + " bytes)")


if __name__ == "__main__":
    main()
