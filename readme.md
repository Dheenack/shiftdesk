# ShiftDesk

A command-line training session desk for LevelShift's L&D team. It registers trainees with scores, produces reports, manages a mentor review queue, supports undo, and keeps an activity log.

## Run template

```bash
python shiftdesk.py < input.txt
```

Input must be redirected from a plain text file. Without it, the program prints `Operation Denied: Please provide input query file(as plain text format)`.

# Features of application
- Application is case insensitive.
- Uses `sys.stdin` to extract input and supports large files too.
- Follows modular approach

# Limitations of application:
- It has non-persistant storage, once the program finishes the data would be lost.
- Limited `.txt` files and can't extract input from other kind of files.
- Limited to CLI mode.

## Files

- `shiftdesk.py` - application
- `sample1.txt`, `sample2.txt` - sample sessions
- `requirements.txt` - no external dependencies
- `docs/` - assessment PDF (source of truth)
- `specs/` - requirements, data model, architecture, test cases, open questions
