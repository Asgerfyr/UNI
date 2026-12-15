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
        self.assertIn("sort-quick", seen)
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


ANSWER = r"""
[[snippet]]
id = "ans-nested-loop"
title = "Answer: nested loop"
topic = "answer"
aliases = ["svar dobbelt loekke", "txt loop", "forklaring dobbelt løkke"]
answer = '''
Cost of the loop

The outer loop runs ${1:n} times.
\[ T(n) = \sum_{i=1}^{${1:n}} i = \frac{n(n+1)}{2} = \Theta(n^2) \]
Inline \(\{1,\dots,n\}\) and a line break \\ and cost \$5 and ${2:the \Theta part}.
- bullet
'''
"""


def vscode_expand(body_lines):
    """Simulate VS Code snippet expansion: placeholders give their default text, and
    backslash-backslash, backslash-dollar, backslash-brace are unescaped; other backslashes stay."""
    s, out, i, depth = "\n".join(body_lines), [], 0, 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s) and s[i + 1] in "\\$}":
            out.append(s[i + 1])
            i += 2
        elif c == "$" and s[i + 1:i + 2] == "{":
            j = i + 2
            while s[j].isdigit():
                j += 1
            if s[j] == ":":
                depth += 1
            i = j + 1
        elif c == "}" and depth:
            depth -= 1
            i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out)


class TestAnswers(unittest.TestCase):
    def load(self, content):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "50-a.toml").write_text(content, encoding="utf-8")
            return lib.load_all(Path(d))

    def test_parse_and_plain(self):
        snips, errors, _ = self.load(ANSWER)
        self.assertEqual(errors, [])
        plain = snips[0].body("answer")
        self.assertIn("runs n times", plain)
        self.assertIn(r"\{1,\dots,n\}", plain)
        self.assertIn("cost $5", plain)
        self.assertIn("the \\Theta part", plain)
        self.assertNotIn("${", plain)
        self.assertIn("\\\\ and", plain)

    def test_vscode_json_roundtrip(self):
        snips, _, _ = self.load(ANSWER)
        entries, _ = gen_vscode.build(snips)
        data = json.loads(json.dumps(entries))
        e = data["Answer: nested loop"]
        expanded = vscode_expand(e["body"])
        self.assertEqual(expanded.rstrip(), snips[0].body("answer").rstrip())
        self.assertIn(r"\[ T(n) = \sum_{i=1}^{n} i = \frac{n(n+1)}{2} = \Theta(n^2) \]", expanded)
        self.assertIn("${1:n}", "\n".join(e["body"]))
        self.assertIn("\\\\[", "\n".join(e["body"]))  # a lone backslash would be mangled by VS Code
        self.assertIn("\\$5", "\n".join(e["body"]))

    def test_prefixes(self):
        snips, _, _ = self.load(ANSWER)
        entries, _ = gen_vscode.build(snips)
        pre = entries["Answer: nested loop"]["prefix"]
        self.assertLessEqual(len(pre), gen_vscode.ANSWER_MAX_PREFIXES)
        for fam in gen_vscode.ANSWER_FAMILIES:
            self.assertTrue(any(p.startswith(fam + "-") for p in pre), fam)
        self.assertTrue(all(p.split("-")[0] in gen_vscode.ANSWER_FAMILIES for p in pre))
        self.assertIn("docx-nested-loop", pre)
        self.assertIn("svar-dobbelt-loekke", pre)
        self.assertEqual(len(pre), len(set(pre)))
        self.assertNotIn("scope", entries["Answer: nested loop"])

    def test_rules(self):
        base = ANSWER.replace("- bullet", "{extra}")
        for extra, msg in (("| a | b |", "table"), ("```\ncode\n```", "code fence"),
                           ("price $x$", "unescaped"), (r"\[ x", "unbalanced")):
            _, errors, _ = self.load(base.replace("{extra}", extra))
            self.assertTrue(any(msg in e for e in errors), (extra, errors))
        _, errors, _ = self.load(ANSWER.replace('id = "ans-nested-loop"', 'id = "nested-loop"'))
        self.assertTrue(any("start with 'ans-'" in e for e in errors))
        _, errors, _ = self.load(ANSWER.replace('"Answer: nested loop"', '"Nested loop"'))
        self.assertTrue(any("start with 'Answer: '" in e for e in errors))
        _, errors, _ = self.load(ANSWER.replace('topic = "answer"', 'topic = "basics"'))
        self.assertTrue(any("only allowed with topic" in e for e in errors))

    def test_latex_extraction(self):
        snips, _, _ = self.load(ANSWER)
        parts = lib.latex_parts(snips[0].answer)
        self.assertEqual(parts, [r"T(n) = \sum_{i=1}^{n} i = \frac{n(n+1)}{2} = \Theta(n^2)", r"\{1,\dots,n\}"])
        self.assertEqual(lib.latex_parts("a \\[\n x = 1\n y \\]\nb"), ["x = 1\ny"])

    def test_search_and_cli(self):
        snips, _, _ = self.load(ANSWER)
        self.assertEqual(lib.search(snips, ["answer", "nested"])[0][1].id, "ans-nested-loop")
        self.assertEqual(lib.search(snips, ["svar", "loekke"])[0][1].id, "ans-nested-loop")
        run = lambda *a: subprocess.run([sys.executable, str(TOOLS / "snip.py"), *a], capture_output=True, text=True)
        r = run("loop", "triangular", "series", "--topic", "answer", "--latex")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("\\[", r.stdout)
        self.assertIn("\\frac", r.stdout)
        r = run("loop", "triangular", "series", "--plain")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("${", r.stdout)
        self.assertIn("\\[", r.stdout)

    def test_real_tree_and_outputs(self):
        snips, errors, _ = lib.load_all()
        self.assertEqual(errors, [])
        entries, _ = gen_vscode.build(snips)
        answers = [s for s in snips if s.topic == "answer"]
        expanded = {vscode_expand(e["body"]).rstrip() for e in entries.values() if e["description"].startswith("[answer]")}
        for s in answers:
            self.assertIn(s.body("answer").rstrip(), expanded)
        md = gen_vscode.answers_md(snips)
        for s in answers:
            self.assertIn(s.id, md)
            self.assertNotIn(s.title, gen_vscode.cheatsheet(snips))


if __name__ == "__main__":
    unittest.main()
