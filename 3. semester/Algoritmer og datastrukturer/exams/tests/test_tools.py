import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
import _sniplib as lib  # noqa: E402
import gen_vscode  # noqa: E402

GOOD = '''
[[snippet]]
id = "quicksort"
title = "Quicksort"
topic = "sorting"
aliases = ["quick sort", "hurtigsortering", "qsort"]
pseudo = """
function quicksort(A, lo, hi):
    swap(${1:A}, ${2:lo}, hi)  $0
    cost = \\\\$5
"""
[[snippet]]
id = "binary-search-tree"
title = "Binary search tree"
topic = "trees"
aliases = ["bst", "binært søgetræ", "søgetræ"]
cpp = "struct Node {};"
'''


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        (cls.dir / "10-good.toml").write_text(GOOD, encoding="utf-8")
        cls.snips, cls.errors, _ = lib.load_all(cls.dir)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def top(self, *words):
        r = lib.search(self.snips, list(words))
        return r[0][1].id if r else None


class TestMatcher(Base):
    def test_loads(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(len(self.snips), 2)

    def test_order_insensitive(self):
        self.assertEqual(self.top("quick", "sort"), "quicksort")
        self.assertEqual(self.top("sort", "quick"), "quicksort")

    def test_danish_alias(self):
        self.assertEqual(self.top("hurtigsortering"), "quicksort")
        self.assertEqual(self.top("Hurtig-Sortering"), "quicksort")

    def test_folding(self):
        self.assertEqual(lib.normalise("Binært Søgetræ Å"), "binaert soegetraee aa".replace("traee", "trae"))
        for q in ("binaert soegetrae", "binart sogetrae", "binært søgetræ", "SØGETRÆ"):
            self.assertEqual(self.top(*q.split()), "binary-search-tree", q)

    def test_separators_ignored(self):
        self.assertEqual(self.top("quick_sort"), "quicksort")
        self.assertEqual(self.top("quicksort"), "quicksort")

    def test_typo(self):
        self.assertEqual(self.top("qiucksort"), "quicksort")
        self.assertEqual(self.top("hurtigsorteirng"), "quicksort")

    def test_prefix(self):
        self.assertEqual(self.top("hurtig"), "quicksort")

    def test_no_match(self):
        self.assertIsNone(self.top("zzzzqqq"))


class TestStrip(unittest.TestCase):
    def test_strip(self):
        self.assertEqual(lib.strip_tabstops("f(${1:int} a, ${2}) $0"), "f(int a, ) ")
        self.assertEqual(lib.strip_tabstops("x = \\$5"), "x = $5")
        self.assertEqual(lib.strip_tabstops("${1:a ${2:b}}"), "a b")
        self.assertEqual(lib.strip_tabstops("${1|up,down|}"), "up")


class TestCheck(unittest.TestCase):
    def run_check(self, content, name="99-bad.toml"):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / name).write_text(content, encoding="utf-8")
            return lib.load_all(Path(d))

    def test_broken(self):
        bad = '''
[[snippet]]
id = "Bad Id"
title = "T"
topic = "nonsense"
aliases = ["x"]

[[snippet]]
id = "ok"
title = "T"
topic = "basics"
aliases = ["x"]
pseudo = "   "
'''
        _, errors, _ = self.run_check(bad)
        text = "\n".join(errors)
        self.assertIn("kebab-case", text)
        self.assertIn("topic 'nonsense'", text)
        self.assertIn("at least one of", text)
        self.assertIn("'pseudo' is empty", text)

    def test_duplicate_and_syntax(self):
        dup = ('[[snippet]]\nid="a"\ntitle="A"\ntopic="basics"\naliases=[]\ncpp="x"\n') * 2
        _, errors, _ = self.run_check(dup)
        self.assertTrue(any("duplicate id" in e for e in errors))
        _, errors, _ = self.run_check("[[snippet\n")
        self.assertTrue(any("cannot parse" in e for e in errors))

    def test_cli_exit_code(self):
        # real tree must at least run; broken file via lib above
        r = subprocess.run([sys.executable, str(TOOLS / "snip.py"), "--check"], capture_output=True, text=True)
        self.assertIn(r.returncode, (0, 1))
        self.assertIn("valid snippets", r.stdout)


class TestVscode(Base):
    def test_json_and_unique_prefixes(self):
        entries, _ = gen_vscode.build(self.snips)
        data = json.loads(json.dumps(entries))
        seen = {}
        for name, e in data.items():
            self.assertLessEqual(len(e["prefix"]), gen_vscode.MAX_PREFIXES)
            for p in e["prefix"]:
                self.assertNotIn(p, seen, f"{p} shared by {name} and {seen.get(p)}")
                seen[p] = name
        self.assertIn("quicksort", seen)
        self.assertIn("quicksort.cpp" if False else "binary-search-tree.cpp", seen)
        self.assertIn("sort quick", seen)
        self.assertIn("hurtigsortering", seen)
        self.assertIn("${1:A}", "\n".join(data["Quicksort (pseudo)"]["body"]))

    def test_real_tree_unique(self):
        snips, _, _ = lib.load_all()
        entries, _ = gen_vscode.build(snips)
        seen = set()
        for e in entries.values():
            for p in e["prefix"]:
                self.assertNotIn(p, seen)
                seen.add(p)


if __name__ == "__main__":
    unittest.main()
