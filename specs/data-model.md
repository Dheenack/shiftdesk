# ShiftDesk – Data Model
(P = PDF page; **[REC]** = recommendation)

## Entities
### Participant (abstract, P3)
| Attribute | Visibility | Type | Rule |
|---|---|---|---|
| `next_id` | class attr | int | starts 1001; incremented after each successful construction |
| `name` | public | str | single word, Title Case, unique per desk |
| `_id` | protected | int | taken only after score validated; exposed read-only as `pid` |
| `__score` | private | int | raw score 0–100; via `score` property/setter (raises `InvalidScoreError`) |
| `weighted_score` | property | int | raw + `bonus()`, capped at 100 |
| `bonus()` | abstract | int | |
| `describe()` | method | str | default in base; overridden in subclasses |

### Subclasses
- `Trainee`: bonus 0; describe → `Trainee`.
- `FastTrackTrainee(Trainee)`: bonus 5; `super().__init__`; describe → `super().describe()` + `+FT` → `Trainee+FT`. Weighted = min(100, raw+5).

### Node / ActivityLog (P3, P6)
- `Node`: `data`, `next` (None).
- `ActivityLog`: `head`, `tail`; `append(data)` (empty-list case then link at tail); `__iter__` generator. Entry data = method name string (`add`, `update`, `request`, `review`, `undo`).

### Desk (P6) – owns all state (no globals)
| Field | Structure | Content |
|---|---|---|
| `people` | `dict` | Title-cased name → Participant, insertion = registration order |
| `review_queue` | `collections.deque` | `append()` / `popleft()`; entries = participant (or name) **[REC: name — see open-questions]** |
| `undo_stack` | `list` of tuples | `("ADD", name)` or `("UPDATE", name, old_score)` |
| `log` | `ActivityLog` | successful logged actions |

Temporary structures: `seen` dict score→name (PAIR, `setdefault`), `counts` dict (DUPES), dict of 3 lists (GROUPS), sorted list from insertion sort (SEARCH).

### Exceptions (P3)
`DeskError(Exception)` ← `InvalidScoreError`, `DuplicateParticipantError`, `ParticipantNotFoundError`, `EmptyQueueError`, `NothingToUndoError`. Message text = the part after `ERROR: ` (see requirements §5).

## Validation
- Type: T/F (case-insensitive) else `unknown type X`.
- Name: `.title()`; lookup uses same conversion.
- Score: `parse_score` → int else `InvalidScoreError` quoting original text; setter enforces 0–100.
- ADD check order: type → duplicate → score. UPDATE: name → score.
- Bands by weighted: A ≥85, B 70–84, C <70. Passed = weighted ≥ 40.

## Lifecycle / operations
- **ADD**: validate → create (takes ID) → store → push `("ADD", name)` → log.
- **UPDATE**: lookup → parse score → push `("UPDATE", name, old_raw)` → set raw → log.
- **UNDO**: pop; ADD → remove participant (ID not reused, `next_id` unchanged); UPDATE → restore old raw. Review queue untouched. UNDO itself is logged but never pushed.
- **REQUEST/REVIEW**: queue enqueue/dequeue; logged; not pushed to undo stack.
- Log appends only on success (decorator appends after the call returns).
- Read-only: TOP, SEARCH, GROUPS, PAIR, DUPES, STATS, CODE, LOG — never logged.
