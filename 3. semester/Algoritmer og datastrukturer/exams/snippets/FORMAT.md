# Snippet source format (TOML, one or more files `snippets/NN-name.toml`)

Python 3.11+ stdlib only (`tomllib`). Each snippet is a `[[snippet]]` table:

```toml
[[snippet]]
id         = "quicksort"                 # unique, kebab-case
title      = "Quicksort"
topic      = "sorting"                   # one of: basics linear hashing recursion sorting heap trees graphs mst design strings complexity
aliases    = ["quick sort", "hurtigsortering", "qsort", "partition sort"]   # English AND Danish, synonyms, abbreviations
complexity = "best O(n log n), avg O(n log n), worst O(n^2); extra space O(log n)"   # optional but wanted wherever it makes sense
notes      = "Pivot choice decides worst case. Not stable. Needs partition()."        # 1-3 short lines: when to use, gotchas
pseudo = '''
function quicksort(A, lo, hi):
    if lo < hi:
        p = partition(A, lo, hi)
        quicksort(A, lo, p - 1)
        quicksort(A, p + 1, hi)
'''
cpp = '''
void quicksort(std::vector<int>& a, int lo, int hi) {
    if (lo >= hi) return;
    int p = partition(a, lo, hi);
    quicksort(a, lo, p - 1);
    quicksort(a, p + 1, hi);
}
'''
```

Rules
- At least one of `pseudo` / `cpp` per snippet (prefer BOTH). Both must be correct and equivalent.
- Aliases: include Danish terms (e.g. "hurtigsortering", "binært søgetræ", "kø", "stak", "hægtet liste", "mindste udspændende træ"),
  English synonyms and common abbreviations (BST, MST, BFS, DFS, PQ). Do NOT list reordered words ("sort quick"):
  the tools match words in any order, ignore case/hyphens/underscores and fold æ->ae ø->oe å->aa (also plain a/o).
- Pseudocode style = the style of the prior exams (see `../../../exam-coach/subjects/doa/material/exams/*.pdf`):
  `function name(params):`, indentation instead of braces, `while ... :`, `if ... :`/`else:`, `for i = 0 to n - 1:`,
  `x = y` assignment, `==` comparison, `null`, `.next`, `.value`, `return`. Short and precise, no prose inside.
- A snippet is ONE thing (one algorithm, one operation, or one data-structure skeleton). Helper functions it needs
  must exist as their own snippet (mention in notes: `needs: partition`).
- Optional tab stops `${1:name}` are allowed in the code: VS Code uses them, `snip.py` strips them. Escape a literal `$` as `\$`.
  Use them sparingly (type names, element type, comparator).
- `complexity` for data-structure snippets: list each operation (e.g. "insert O(1), find O(n)").
- Keep each body short enough to type/paste in an exam: typically 5-35 lines.

## Comment requirement (every snippet with code)
The student reads these under time pressure, so the code must explain itself:
- Start every `pseudo` and `cpp` body with a 2-5 line header comment: what the function does, its inputs (type/meaning),
  what it returns or modifies (in place?), and the data flow in one sentence (e.g. "scans A left to right; i marks the
  end of the sorted prefix; returns the index of x or -1").
- Then comment every meaningful line or block (trailing `# ...` / `// ...` or a line above): what it does AND why,
  including loop invariants, what pointers/indices mean at that point, base cases, edge cases (empty, null, one element),
  and the update that makes progress/terminates. Mark helper calls with what they return.
- Pseudocode comments start with `#`, C++ comments with `//`. Plain English, short (aim < 90 chars per line).
- NEVER use `$` or backticks in comments (VS Code would read `$word` as a variable) and never write three single quotes.
- Comments must not change the code: strip the comments and the code must be identical.

## Checklists (topic = "checklist", file `snippets/9N-*.toml`)
Used AFTER writing an answer, to spot what was forgotten. Instead of `pseudo`/`cpp` use a `checklist` field; the tools
turn it into a `#` (pseudo) and `//` (cpp) comment block so it can be pasted into any answer file:
```toml
[[snippet]]
id = "check-graph"
title = "Checklist: Graphs"
topic = "checklist"
aliases = ["checklist graph", "tjekliste graf", "check graph", "graf tjek"]
tags = ["graph", "graf", "directed", "sparse", "adjacency"]   # the topic keywords: `snip graph` and `snip checklist graph` find it
notes = "one line: when to use it"
checklist = '''
## Definition and type
[ ] directed or undirected? weighted? (state it)
## Representation
[ ] adjacency list: space O(V+E) ...
'''
```
- Every item starts with `[ ] ` and is a concrete thing to MENTION or CHECK (precise: formulas, complexities, assumptions,
  edge cases, definitions, what the examiner expects written out). Section headers `## Name`. 8-30 items, short lines.
- Title always starts with "Checklist: ". Aliases include "checklist <topic>", "tjekliste <emne>", "check <topic>", Danish terms.
- `tags` holds the topic keywords (English + Danish) so that searching `snip graph`/`snip graf` lists the checklist.
