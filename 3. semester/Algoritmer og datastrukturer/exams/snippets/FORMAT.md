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
