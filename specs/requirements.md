# ShiftDesk – Requirements
Source: `docs/Python_DSA_Coding_Assessment_ShiftDesk.pdf` (P = PDF page). Items marked **[REC]** are recommendations, not PDF text.

## 1. Overview (P1)
- Python 3.10+, deliverables `shiftdesk.py` + `requirements.txt` (pip freeze, empty OK), built in a venv.
- Reads commands from stdin, one result (one or more lines) per command; output compared character by character.

## 2. Input / Output (P1)
- Line 1: integer N (≤ 1000). Next N lines: one command each.
- Command word and type letter are case-insensitive (`add t asha 82` == `ADD T Asha 82`).
- Read via `sys.stdin` or `input()`. Print only through `show(*parts, sep=" ")`.
- Assumed valid input (P2): correct argument count; k, target, SEARCH value are integers; names are single alphabetic words.

## 3. Business rules (P1)
- Kinds: `T` Trainee (bonus 0, weighted = raw); `F` FastTrackTrainee (bonus 5, weighted = min(100, raw+5)).
- Raw score: integer 0–100, else invalid.
- Name: single word, stored Title Case; unique after conversion.
- ID: starts 1001, +1 per successful ADD. Failed ADD consumes no ID. IDs never reused after UNDO.
- All reports (TOP, SEARCH, GROUPS, PAIR, DUPES, STATS) use weighted score. UPDATE changes raw score.
- Every successful ADD/UPDATE/REQUEST/REVIEW/UNDO is logged (see §5 `@logged`); read-only commands and errors are not (P4 sample).

## 4. Commands (P2)
| Command | Rule | Success output |
|---|---|---|
| `ADD <T\|F> <name> <score>` | Checks in order: type → duplicate name → score | `ADDED Asha (ID 1001) weighted=82` |
| `UPDATE <name> <score>` | Checks: name exists → score | `UPDATED Meena 75 -> 85 weighted=85` |
| `TOP <k>` | Highest weighted first; ties name A–Z; k > count → everyone | `1. Ravi 90 Trainee` (`rank. Name weighted kind`; kind = `Trainee` or `Trainee+FT`); none: `NO PARTICIPANTS` |
| `SEARCH <score>` | Is any weighted score equal? Own insertion sort + binary search | `FOUND 85` / `NOT FOUND 86` |
| `GROUPS` | Bands by weighted: A ≥85, B 70–84, C <70; names A–Z in band; always 3 lines; empty band `-` | `A: Dev, Meena, Ravi` |
| `PAIR <target>` | Two different participants whose weighted scores sum to target; scan in registration order, first match wins; partner = earliest registered with needed score; names printed A–Z | `PAIR Dev + Ravi = 175` / `NO PAIR` |
| `DUPES` | Weighted scores shared by ≥2 participants, ascending, with count | `85 x2` / `NO DUPLICATES` |
| `STATS` | Count, average weighted (2 decimals), number with weighted ≥ 40 | `COUNT=4 AVG=85.50 PASSED=4`; none: `NO PARTICIPANTS` |
| `REQUEST <name>` | Enqueue to mentor review queue (FIFO) | `QUEUED Ravi (position 1)` |
| `REVIEW` | Dequeue front | `REVIEWING Ravi` |
| `UNDO` | Reverse most recent ADD or UPDATE (LIFO). REQUEST/REVIEW/UNDO not undoable. Review queue unaffected | `UNDONE ADD Kiran` / `UNDONE UPDATE Meena back to 75` |
| `CODE <name>` | Sum of digits of participant ID; must use recursion | `CODE Ravi = 5` |
| `LOG` | Activity log in order, numbered from 1 | `1. add`; empty: `LOG EMPTY` |

## 5. Errors (P2)
Each prints one line `ERROR: ...`; processing continues.
| Situation | Output |
|---|---|
| Type not T/F | `ERROR: unknown type X` |
| Name exists | `ERROR: Asha already exists` |
| Score non-integer or outside 0–100 | `ERROR: invalid score 105` (value exactly as typed, e.g. `abc`) |
| Name not registered (UPDATE, REQUEST, CODE) | `ERROR: Ghost not found` |
| REVIEW on empty queue | `ERROR: review queue is empty` |
| UNDO with empty stack | `ERROR: nothing to undo` |
| Unknown command word | `ERROR: unknown command HELLO` |

## 6. Mandatory design (P3) — marks awarded for structure
- **Setup**: venv; `requirements.txt` from `pip freeze`.
- **Functions**: `show(*parts, sep=" ")` (default arg; all output through it); `parse_score(text)` → int (raises `InvalidScoreError("invalid score <text>")`).
- **Classes**: `Participant` with class attribute `next_id`; instance attrs in `__init__`; protected `_id`; private `__score`.
- **Encapsulation**: `score` `@property` + setter validating 0–100 and raising; read-only `pid` property; `weighted_score` property using `bonus()`.
- **Abstraction**: `Participant` is an `abc` ABC with abstract `bonus()`.
- **Inheritance/polymorphism**: `Trainee`, `FastTrackTrainee` override `bonus()` and `describe()`; `FastTrackTrainee` uses `super()` in `__init__` and `describe()` (extends `Trainee`, adds `+FT`). Reports must not check types.
- **Exceptions**: base `DeskError`; `InvalidScoreError`, `DuplicateParticipantError`, `ParticipantNotFoundError`, `EmptyQueueError`, `NothingToUndoError`. One try/except in main loop prints all errors.
- **Pythonic**: at least one each: lambda (sort key), `map` and `filter` (STATS), comprehension (e.g. GROUPS), decorator, generator.
- **Collections**: `dict` for participants (registration order); `list` as stack with tuple entries; `collections.deque` queue; set/dict hashing for PAIR and DUPES.
- **Linked list**: self-written singly linked `Node(data, next)` and log keeping `head` and `tail`; no Python list for the log.
- **Decorator/generator**: `@logged` (`*args, **kwargs`) on `add, update, request, review, undo`; appends method name only when method finishes without error. Log class `__iter__` is a generator (`yield`).
- **Sorting/searching**: TOP = built-in `sorted()` with key; SEARCH = own insertion sort (no `sort()`/`sorted()`) + iterative binary search.
- **Recursion**: `digit_sum(n)`, base case + recursive case, no loops.
- **Not allowed**: external libraries; global variables for participant data (keep in a class); copied solutions.

## 7. Complexity (P7)
ADD/UPDATE/REQUEST/REVIEW/UNDO O(1); TOP O(n log n); SEARCH O(n²) build + O(log n) lookup; GROUPS/DUPES/STATS/PAIR O(n) (GROUPS adds name sort); LOG O(n); CODE O(d) time and stack.

## 8. Guidance (P6–7, non-mandatory "should")
- Validate score before taking an ID. Abstract class must refuse instantiation.
- Functions ≤ ~25 lines; descriptive names; entry under `if __name__ == "__main__":`.
- Write ≥5 own tests: scores 0 and 100; FastTrack 98 caps at 100; UNDO twice; REVIEW after UNDO of ADD; PAIR with equal scores.
- Main loop: read all lines, N from first, dispatch with if/elif on uppercased first word.
- Insertion sort returns a new list; binary search returns index or -1.

## 9. Project-level constraints (from CLAUDE.md, not PDF)
- All code in `shiftdesk.py`; stdlib only; `sys.stdin.isatty()` check → `Operation Denied: Please provide input query file(as plain text format)`; document algorithms as `name of algorithm - reason for using`; do not alter sample files.
