# Exam toolkit (DOA) - quick start

Python 3.11+, nothing to install. Run everything from the `exams` folder.

1. `python tools/snip.py quick sort` : find code (any word order, Danish or English, typos ok).
2. `python tools/snip.py quicksort --cpp -c` : only C++, copied to clipboard (`--pseudo` for pseudocode).
3. `python tools/draw.py "bst 42 15 68 8 30"` : open the drawing editor pre-filled.

Step-by-step pictures in the editor (prefix `step`, one picture per step, captions with the arithmetic; press `?` there for the full list):

    python tools/draw.py "step hash 11 quadratic 12 23 34 45 56"      # probes, collisions (red), free slot (green)
    python tools/draw.py "step hash 11 double 12 23 34 R=7"           # also: linear, chaining; find K / delete K (tombstones)
    python tools/draw.py "step sort quick 5 3 8 1 4"                  # bubble | insertion | selection | merge | quick
    python tools/draw.py "step search binary 1 3 5 7 9 11 find 7"     # lo / mid / hi
    python tools/draw.py "step heapify 9 4 7 1 8 2"                   # also: step heapsort 5 3 8 1 4
    python tools/draw.py "graph A-B:4 B-C:2 A-C:7 | step dijkstra A"   # also: step bfs A, step dfs A
    (existing: avl/bst/heap first, then step insert 25, step delete 15, step extract)

Editor help while typing (all generated from one grammar table in `draw/index.html`):

- Suggestions under the command box: type `s`, `step `, `step hash `, `template graph ` ... ; Tab or click accepts, arrows choose, Esc closes; chips on phones. A syntax line shows the expected arguments. Danish aliases work (`indsæt`, `søgetræ`, `skabelon`).
- `template graph directed` (also `undirected` / `bidirectional`, `weighted`), `template bst|avl|heap|hash|list|array|tree|dijkstra|step hash|step sort|exam avl|exam hash ...` writes an editable command into the box (it is NOT run; edit, then Enter). The **Templates** button lists them all.
- `?` opens help grouped as "I want to draw / step through / edit", each with a copyable example and a "use" button.
- Shortcuts: `sort quick 5 3 8`, `search binary ... find 7`, `heapsort ...`, `dijkstra A`, `bfs A`, `dfs A` = `step ...`. The `viz` panel (text flow, play controls, complexity) is unchanged.

- Click or focus the empty command box and every command is listed, grouped by task, with `step`, `template`, `viz` and `help` starred at the top. On an empty box ArrowUp still browses history (ArrowDown moves into the list); once you type, arrows choose suggestions.
- The Visualizer (`viz`) input has the same suggestions, driven by the chosen algorithm (operation words, `key=value` options and their values, vertex names for `start=`/`goal=`), a live syntax line, a clickable example and an "Input rules" box. Separators as the parser reads them: `|` or a new line between operations, spaces or commas between values, `key=value` anywhere, `;` only inside lists like `blocked=B;C`.
- Any colour: the last item in the colour row is a wheel + hex field (`#rgb` / `#rrggbb`, Enter or leaving the field applies; target: line + text, fill, or text only) and the last custom colours are kept as swatches (localStorage, optional). Command: `color #ff8800 [fill|line|text]` (also `colour`, `farve`, colour names). Hex colours are stored as plain strings, so PNG, SVG and JSON keep them.

- Text: the **Text** tool (key T) + click on the canvas opens an inline editor (Enter confirms, Esc cancels); or the command `text Hello world 200 100` (x y optional). Double-click (double-tap, or press and hold) any text, including captions of `step` pictures, node labels and edge weights, to edit it. Edits to step pictures live in the drawing (autosave, JSON, SVG, PNG); re-running the `step` command redraws and drops them (Ctrl+Z restores).
- Help (`?`): tabs (Commands, Templates, Colours, How to edit text, Full reference), search, and a drag handle on its left edge to resize (width remembered; full width on phones). The interface is always light, whatever the OS theme.

- Separators in the editor's command box: `;` starts a NEW, independent command (`avl 5 3 8; graph A-B B-C`); `|` chains follow-ups on the structure just built (`avl 5 3 8 | insert 7 | delete 3 | step insert 9`, `hash 11 quadratic 12 23 | insert 34 | find 34`, `heap min 5 3 8 | extract`). Follow-ups: insert, delete, extract, find, step insert/delete/extract/dijkstra/bfs/dfs, dijkstra/bfs/dfs, plus color, text, layout, fit, bf. A follow-up with nothing drawn gives "insert needs a structure first: write e.g. avl 5 3 | insert 7"; a standalone command after `|` runs but suggests `;`; the old `bst 5 3; insert 4` still works and shows a tip. Suggestions follow the rule (after `|` only follow-ups valid for the current structure, after `;` every command). Each command is flagged standalone / followup / both in the grammar table, which also drives the help badges. In the `viz` box and `viz ...` commands `|` still separates operations.

- In the Visualize input the arrow keys always just move the cursor; accept suggestions with Tab or a click/tap, close with Esc, move the highlight with Ctrl+Up/Down.

On Windows use `py` or `python`. More: `--list [topic]`, `--complexity [words]`, `-n 2` (pick result 2), `--check`.
Printed code is plain (tab stops removed), so selecting and pasting it is safe.

## Search by alias (any order, ae/oe/aa = æ/ø/å, hyphens ignored)

    python tools/snip.py hurtigsortering      # Danish name for quicksort
    python tools/snip.py sort quick           # word order does not matter
    python tools/snip.py bst slet             # BST delete
    python tools/snip.py binaer soeg          # "binær søgning" typed without æ
    python tools/snip.py --complexity heap    # one line per match

Several matches give a numbered list: type the number, or repeat with `-n NUMBER`.

## Answer templates (text for Word)

Prose answers with LaTeX math (topic `answer`, ids `ans-...`, all listed with full text in `generated/ANSWERS.md`).

- VS Code prefixes: `ans-`, `svar-`, `txt-`, `docx-` + the name words, e.g. `ans-nested-loop`, `svar-dobbelt-loekke`, `docx-master`.
  Type `ans`, `svar`, `txt` or `docx`; works in plaintext, markdown, latex, untitled and C++ files (no scope set; only these four
  prefix families are used, so the C++ list is not flooded). Tab jumps between the parts to tailor.
- Terminal: `python tools/snip.py answer loop`, `svar loekke`, `--topic answer` (list all). `--plain` prints ready-to-paste text
  (tab stops replaced by their default words), `-c` copies it. Without `--plain` the tab stops (`${1:n}`) stay visible.
- Math into Word: `python tools/snip.py svar loekke --latex -c` prints/copies only the formulas (`\[ \]` and `\( \)` removed).
  In Word press Alt+= (equation box), paste the LaTeX, then Space/Enter to convert (WordMat: paste into its LaTeX input).
  Pasting a whole answer from VS Code: convert each `\[ ... \]` line the same way.

## Add a snippet

Write a `[[snippet]]` in `snippets/NN-name.toml`; format and rules are in `snippets/FORMAT.md`.
Then `python tools/snip.py --check` (must say 0 errors) and `python tools/gen_vscode.py`.

## Regenerate

`python tools/gen_vscode.py` writes (idempotent):
- `../.vscode/exam.code-snippets` (VS Code snippets),
- `generated/CHEATSHEET.md` (everything by topic), `generated/COMPLEXITY.md` (one table) and `generated/ANSWERS.md` (answer templates, full text).

Tests: `python -m unittest discover -s tests`.

## VS Code

Open the course folder (the one that contains `.vscode`) as the workspace. Type a prefix and press Tab or Enter
in the suggestion list. Each snippet has many prefixes: id, aliases, with spaces/hyphens/underscores/none,
Danish folded to ae/oe/aa, and word-order variants. Pseudocode uses the plain prefix (`quicksort`); the C++
version has `.cpp` appended (`quicksort.cpp`), so the two never collide. Tab stops (`${1:int}`) are kept: Tab jumps between them.

- In plain `.txt` files suggestions may not pop up on their own: press Ctrl+Space, or set the language mode
  (bottom right) to C++, or set `"editor.snippetSuggestions": "top"` and `"editor.quickSuggestions": {"other": true}`
  in settings.
- Fallback that always works: run the command "Insert Snippet" (F1 / Ctrl+Shift+P), then type the prefix.
  Bind a key: Ctrl+K Ctrl+S, search "Insert Snippet", assign a shortcut (or add to `keybindings.json`:
  `{ "key": "ctrl+alt+s", "command": "editor.action.insertSnippet" }`).

## Git push

    git add -A && git commit -m "exam notes" && git push

## Where things live

- `draw/index.html` : drawing editor (trees, heaps, graphs, ...), opened by `tools/draw.py` or directly in a browser.
- `notes/` : notes. `snippets/` : snippet sources. `generated/` : cheat sheet and complexity table (do not edit).
