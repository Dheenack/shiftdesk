# Project Instructions for Claude Code
## 1. Project objective

- Build a Python CLI application name ShiftDesk for managing Learning & Development (L&D) data, strictly following the requirements in docs/.

- The application must run using stdin redirection:
```bash
python3 shiftdesk.py < input.txt
```
# 2. Mandatory constraints
- The entire application implementation MUST reside in `shiftdesk.py` including helper classes/functions.
- Do not create or use additional Python modules or packages.
- You may organize app.py into classes, functions, and logical sections.
- Choose classes, responsibilities, data structures, and internal components based on the documented requirements.
- Do not assume an architecture before analyzing the PDF.
- Use only Python standard-library modules unless the PDF explicitly requires otherwise.
- Stricly do not introduce databases, external APIs, web frameworks, or unnecessary dependencies unless explicitly required.
- Strictly do not use another AI/LLM or external AI service.
- Make the solution efficient to the complexities and strictly use only mentioned data structures and algorithms if pdf mentions
- Maintain the complexities as said in the requirement pdf.
# 3. Requirements authority

>The PDF files under docs/ are the source of truth.

#### When requirements conflict:

- Follow explicit mandatory requirements.
- Follow specified input/output contracts.
- Follow mandatory architecture and design constraints.
- Follow remaining functional requirements.
- Do not silently resolve ambiguous requirements. Document them for clarification.

> Never invent missing requirements.

# 4. Development workflow

#### Follow these phases:

- Analyze all relevant PDF requirements.
Create structured Markdown specifications under specs/.
- Identify ambiguities, contradictions, edge cases, and dependencies.
- Design the architecture, classes, data structures, and algorithms.
- Produce an implementation plan.
- Implement incrementally in `shiftdesk.py`.
- Audit the implementation against every mandatory requirement.

> Do not start implementation before the specifications and architecture are reviewed.

# 5. Architecture requirements
- Select an architecture appropriate to the project's complexity.
- Maintain separation of responsibilities even though implementation is in one file.
Use meaningful classes and functions where justified.
- Avoid unnecessary abstractions, inheritance, design patterns, and overengineering.
- Preserve data integrity and validation rules.
- Handle specified error conditions explicitly.
- Follow the PDF's mandatory implementation strategies exactly.
- Use OOPS concepts and efficient data structures to reduce complexities after getting approval in plan.
# 6. CLI requirements
- Read input from standard input using `sys.stdin`.
- Support the exact input format defined in the PDF.
- Produce the exact required output format.
- Do not print debug messages, banners, prompts, or progress messages to stdout unless explicitly required.
- Send diagnostics to `stderr` when appropriate.
- Print outputs and errors with `print()` only through your `show()` helper 
- Ensure redirected input works correctly.
Handle EOF, malformed input, invalid values, and other documented error cases.
# 7. Coding requirements
- Keep all application code in `shiftdesk.py`.
- Follow PEP 8 where compatible with mandatory requirements.
- Use clear naming and maintainable code.
- Avoid duplicated logic and .
- Avoid unnecessary comments and docstrings.
- Do not hardcode sample outputs or special-case sample inputs.
- Use the sample inputs I have created in root directory for testing and do not alter those pre-written sample text files.
- Do not change specified behavior simply to make tests pass.
- use `sys.stdin.isatty()` to manage the absence of input file on execution and in such case provide error message `Operation Denied: Please provide input query file(as plain text format)`
- document all the necessary functions specifically used in this project and for common functionalities like search algorithms mention detail in format of `name of algorithm - reason for using` 
> Not allowed: external libraries, global variables for the participant data (keep it inside a class), and copying a ready-made solution.
# 8. Testing requirements
- Derive test cases from the PDF.
- Let me test the program manually through my interactions and files.
- Never weaken or delete a requirement to pass a test.
# 9. Token and context efficiency
- Read only the files relevant to the current task.
- Do not repeatedly summarize the entire PDF.
- Treat the Markdown specifications as the persistent project knowledge base.
- Avoid unnecessary subagents and repeated architectural discussions.
- Do not regenerate completed documents without a specific reason and approval.
- Make focused changes instead of rewriting the entire application.
- Keep responses and progress reports concise.
- Before finishing, update the implementation checklist and report only outstanding issues.
# 10. File creation policy

**Allowed**:

- shiftdesk.py
- Markdown files in specs/
- Test input and expected-output files.

> Do not create additional application modules. Temporary files may be created for testing but should be removed when no longer needed.

# 11. Completion criteria

The project is complete only when:

- All documented functional requirements are implemented.
- Mandatory architecture and design requirements are satisfied.
- Input/output contracts are respected.
- Documented error scenarios are handled.
- No application implementation exists outside shiftdesk.py.
- No undocumented functionality or module or package has been introduced.