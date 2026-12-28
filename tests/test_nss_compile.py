"""Unit tests for the Nitroplus NSS -> LRVN compiler."""

from __future__ import annotations

import struct
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import nss_compile


class TestNssCompile(unittest.TestCase):
    def test_norm_helpers(self) -> None:
        self.assertEqual(nss_compile.norm_img_stem("cg/bg/bg01.png"), "bg01")
        self.assertEqual(nss_compile.norm_voice_id("vo/saya_01.ogg"), "vo_saya_01")
        self.assertTrue(nss_compile.norm_scene_id("01_test.nss").isascii())

    def test_encode_lrvn_roundtrip(self) -> None:
        st = nss_compile.StrTab()
        ops = [(1, [st.intern("Speaker"), st.intern("vo_01"), st.intern("Hello.")])]
        blob = nss_compile.encode_lrvn(ops, st)
        magic, ver, op_count, _ = struct.unpack_from("<4sIII", blob, 0)
        self.assertEqual(magic, b"LRVN")
        self.assertEqual(ver, 1)
        self.assertEqual(op_count, 1)


if __name__ == "__main__":
    unittest.main()
