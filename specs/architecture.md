# ShiftDesk – Architecture
(**Stated** = PDF; **[REC]** = recommendation, needs approval per CLAUDE.md §4/§5.) Everything lives in `shiftdesk.py`.

## Mandatory components (stated, P3 & P6)
| Component | Responsibility |
|---|---|
| `DeskError` + 5 subclasses | Domain errors; single catch in main loop |
| `show(*parts, sep=" ")` | Only path to `print()` |
| `parse_score(text)` | text → int or `InvalidScoreError` |
| `Participant` (ABC), `Trainee`, `FastTrackTrainee` | Entities, encapsulation, polymorphism |
| `Node`, `ActivityLog` | Hand-written singly linked list, generator `__iter__` |
| `logged` decorator | Appends `func.__name__` to `self.log` after success |
| `Desk` | Owns `people`, `review_queue`, `undo_stack`, `log`; command methods and reports |
| `insertion_sort(values)`, `binary_search(arr, target)` | Hand-written; separate functions called by SEARCH |
| `digit_sum(n)` | Recursive; base case `n < 10` returns n; else `n % 10 + digit_sum(n // 10)` |
| Main loop under `if __name__ == "__main__":` | Parse, dispatch if/elif, `try/except DeskError` |

## Suggested additions [REC]
- `main()` + `process_command(desk, line)`, keeping functions ≤ ~25 lines.
- Dispatch stays if/elif (stated); optional `Desk._get(name)` (stated in P6 guide) applies `.title()` and raises `ParticipantNotFoundError`.
- `Desk._make_participant(kind, name, score)` factory keyed on type letter (only place that knows T/F; reports stay polymorphic).
- `isatty()` guard in `main()` (CLAUDE.md).

## Processing flow
1. If `sys.stdin.isatty()` → error message (per CLAUDE.md) and exit.
2. Read all lines; N = first; iterate next N.
3. Split; uppercase first word; if/elif dispatch to `Desk` methods.
4. Each method returns/prints via `show`; any `DeskError` caught once → `show("ERROR:", err)`.
5. `@logged` methods append to log only if no exception.

## Algorithms & complexity (P3, P7)
| Module | Algorithm - reason | Complexity |
|---|---|---|
| ADD/UPDATE/REQUEST/REVIEW/UNDO | dict / deque / list-end ops - constant-time | O(1) |
| TOP | `sorted(key=lambda p: (-p.weighted_score, p.name))` then `[:k]` - built-in sort + tie-break | O(n log n) |
| SEARCH | Insertion sort (own) + iterative binary search - required | O(n²) build, O(log n) lookup |
| GROUPS | dict of 3 lists, one pass; names sorted via comprehension | O(n) + name sort |
| DUPES | hash frequency count (`counts.get`) then keep >1, ascending | O(n) (+ sort of distinct duplicate keys) |
| STATS | `map` for scores, `filter` for ≥40, `:.2f` average | O(n) |
| PAIR | hash `seen` score→name, check `target - score` before inserting, `setdefault` keeps earliest | O(n) |
| LOG | generator traversal of linked list | O(n) |
| CODE | recursion on digits | O(d) time/stack |
| UNDO | stack (LIFO) of tuples - reverses most recent action | O(1) |
| REQUEST/REVIEW | deque (FIFO) - first come first served | O(1) |

## Design principles (stated/derived)
- Encapsulation (`__score`, `_id`, properties); abstraction (ABC); polymorphism (reports call `weighted_score`/`describe()` without type checks); open for new kinds (Mentor adds a subclass + factory entry only — P8 follow-up question).
- No globals for participant data; no external libs; avoid over-engineering (CLAUDE.md §5).
- Validate score before consuming an ID (P5).
- Document each non-trivial algorithm in format `name of algorithm - reason for using` (CLAUDE.md §7).
