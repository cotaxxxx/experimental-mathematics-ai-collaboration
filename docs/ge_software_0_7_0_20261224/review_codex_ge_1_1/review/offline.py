"""Linux sandbox helper for the numerical package review, run with python -I -S.
Usage: python -I -S review/offline.py v110 -m geoenclosure.selftest --backend stdlib
or     python -I -S review/offline.py v110 review/numeric.py
"""

import ctypes as c
import errno
import os
import runpy
import sys
from pathlib import Path


def offline():
    lib = c.CDLL("libseccomp.so.2")
    lib.seccomp_init.restype = c.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
    lib.seccomp_rule_add.argtypes = [c.c_void_p, c.c_uint32, c.c_int, c.c_uint]
    lib.seccomp_load.argtypes = [c.c_void_p]
    ctx = lib.seccomp_init(0x7FFF0000)
    if not ctx:
        raise RuntimeError("seccomp_init")
    for syscall in (
        b"socket",
        b"connect",
        b"bind",
        b"listen",
        b"accept",
        b"accept4",
        b"sendto",
        b"sendmsg",
    ):
        num = lib.seccomp_syscall_resolve_name(syscall)
        if num >= 0 and lib.seccomp_rule_add(ctx, 0x50000 | errno.EPERM, num, 0):
            raise RuntimeError(syscall)
    if lib.seccomp_load(ctx):
        raise RuntimeError("seccomp_load")


if __name__ == "__main__":
    base = Path.cwd()
    src = (base / sys.argv[1]).resolve()
    (base / "isolated").mkdir(exist_ok=True)
    os.environ.clear()
    os.environ.update(
        {
            "PATH": "/usr/bin:/bin",
            "LC_ALL": "C.UTF-8",
            "HOME": str(base / "isolated"),
            "TMPDIR": str(base / "isolated"),
        }
    )
    sys.dont_write_bytecode = True
    offline()
    sys.path.insert(0, str(src))
    if sys.argv[2] == "-m":
        sys.argv = sys.argv[3:]
        runpy.run_module(sys.argv[0], run_name="__main__", alter_sys=True)
    else:
        sys.argv = sys.argv[2:]
        runpy.run_path(sys.argv[0], run_name="__main__")
