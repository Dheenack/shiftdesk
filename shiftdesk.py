'''
Project name: ShiftDesk
Project description: The software for to maintain L&D data where trainees are registered with a score, a few reports are produced from those scores,
trainees can ask for a mentor review, mistakes can be undone, and every successful action is written to an activity log.
Author: Dheena S
Date created: 17/12/2026
'''
import sys
from abc import ABC, abstractmethod
from collections import deque
from functools import wraps


class DeskError(Exception):
    pass


class InvalidScoreError(DeskError):
    pass


class DuplicateParticipantError(DeskError):
    pass


class ParticipantNotFoundError(DeskError):
    pass


class EmptyQueueError(DeskError):
    pass


class NothingToUndoError(DeskError):
    pass


class UnknownTypeError(DeskError):
    pass


class UnknownCommandError(DeskError):
    pass

#* Helper function for displaying output data
def show(*parts, sep=" "):
    print(sep.join(str(p) for p in parts))


def parse_score(text):
    try:
        return int(text,10) # converts to decimal int
    except ValueError:
        raise InvalidScoreError(f"invalid score {text}") from None


def digit_sum(n):
    # Recursion - required for CODE; one call per digit, base case is a single digit
    if n < 10: # base case
        return n
    return n % 10 + digit_sum(n // 10) # recursive case


def insertion_sort(values):
    # Insertion sort - required for SEARCH; builds a new sorted list by shifting larger items right
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def binary_search(arr, target):
    # Binary search (iterative) - required for SEARCH; halves the sorted range each step
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


class Participant(ABC):
    next_id = 1001

    def __init__(self, name, score):
        self.name = name
        self.score = score
        self._id = Participant.next_id
        Participant.next_id += 1

    @property
    def pid(self):
        return self._id

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        if not isinstance(value, int) or not 0 <= value <= 100:
            raise InvalidScoreError(f"invalid score {value}")
        self.__score = value

    @property
    def weighted_score(self):
        return min(100, self.score + self.bonus())

    @abstractmethod
    def bonus(self):
        ...

    def describe(self):
        return "Participant"


class Trainee(Participant):
    def bonus(self):
        return 0

    def describe(self):
        return "Trainee"


class FastTrackTrainee(Trainee):
    def __init__(self, name, score):
        super().__init__(name, score)

    def bonus(self):
        return 5

    def describe(self):
        return super().describe() + "+FT"


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class ActivityLog:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.data
            current = current.next


def logged(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        self.log.append(func.__name__)
        return result
    return wrapper


class Desk:
    KINDS = {"T": Trainee, "F": FastTrackTrainee}

    def __init__(self):
        self.people = {}
        self.review_queue = deque()
        self.undo_stack = []
        self.log = ActivityLog()

    def _get(self, name):
        key = name.title()
        if key not in self.people:
            raise ParticipantNotFoundError(f"{key} not found")
        return self.people[key]

    @logged
    def add(self, kind, name, score_text):
        kind = kind.upper()
        if kind not in self.KINDS:
            raise UnknownTypeError(f"unknown type {kind}")
        name = name.title()
        if name in self.people:
            raise DuplicateParticipantError(f"{name} already exists")
        person = self.KINDS[kind](name, parse_score(score_text))
        self.people[name] = person
        self.undo_stack.append(("ADD", name))
        show("ADDED", name, f"(ID {person.pid})", f"weighted={person.weighted_score}")

    @logged
    def update(self, name, score_text):
        person = self._get(name)
        new_score = parse_score(score_text)
        old_score = person.score
        person.score = new_score
        self.undo_stack.append(("UPDATE", person.name, old_score))
        show("UPDATED", person.name, f"{old_score} -> {new_score}", f"weighted={person.weighted_score}")

    @logged
    def request(self, name):
        person = self._get(name)
        self.review_queue.append(person.name)
        show("QUEUED", person.name, f"(position {len(self.review_queue)})")

    @logged
    def review(self):
        if not self.review_queue:
            raise EmptyQueueError("review queue is empty")
        show("REVIEWING", self.review_queue.popleft())

    @logged
    def undo(self):
        if not self.undo_stack:
            raise NothingToUndoError("nothing to undo")
        action, name, *old = self.undo_stack.pop()
        if action == "ADD":
            del self.people[name]
            show("UNDONE ADD", name)
        else:
            self.people[name].score = old[0]
            show("UNDONE UPDATE", name, "back to", old[0])

    def top(self, k):
        if not self.people:
            show("NO PARTICIPANTS")
            return
        # sorted() with key - weighted score descending, name A-Z as tie-break
        ranked = sorted(self.people.values(), key=lambda p: (-p.weighted_score, p.name))
        for rank, p in enumerate(ranked[:max(k, 0)], 1):
            show(f"{rank}.", p.name, p.weighted_score, p.describe())

    def search(self, target):
        ordered = insertion_sort([p.weighted_score for p in self.people.values()])
        found = binary_search(ordered, target) != -1
        show("FOUND" if found else "NOT FOUND", target)

    def groups(self):
        bands = {"A": [], "B": [], "C": []}
        for p in self.people.values():
            score = p.weighted_score
            bands["A" if score >= 85 else "B" if score >= 70 else "C"].append(p.name)
        for band, names in bands.items():
            show(f"{band}:", ", ".join(sorted(n for n in names)) or "-")

    def pair(self, target):
        # Hash map (dict) - one pass; setdefault keeps the earliest registered holder of each score
        seen = {}
        for p in self.people.values():
            partner = seen.get(target - p.weighted_score)
            if partner is not None:
                first, second = sorted((partner, p.name))
                show("PAIR", first, "+", second, "=", target)
                return
            seen.setdefault(p.weighted_score, p.name)
        show("NO PAIR")

    def dupes(self):
        # Frequency count (dict) - single pass to find shared weighted scores
        counts = {}
        for p in self.people.values():
            counts[p.weighted_score] = counts.get(p.weighted_score, 0) + 1
        shared = sorted(score for score, c in counts.items() if c > 1)
        for score in shared:
            show(score, f"x{counts[score]}")
        if not shared:
            show("NO DUPLICATES")

    def stats(self):
        if not self.people:
            show("NO PARTICIPANTS")
            return
        scores = list(map(lambda p: p.weighted_score, self.people.values()))
        passed = len(list(filter(lambda s: s >= 40, scores)))
        show(f"COUNT={len(scores)}", f"AVG={sum(scores) / len(scores):.2f}", f"PASSED={passed}")

    def code(self, name):
        person = self._get(name)
        show("CODE", person.name, "=", digit_sum(person.pid))

    def show_log(self):
        empty = True
        for number, entry in enumerate(self.log, 1):
            show(f"{number}.", entry)
            empty = False
        if empty:
            show("LOG EMPTY")


def process_command(desk, line):
    parts = line.split()
    command, args = parts[0].upper(), parts[1:]
    if command == "ADD":
        desk.add(*args)
    elif command == "UPDATE":
        desk.update(*args)
    elif command == "TOP":
        desk.top(int(args[0]))
    elif command == "SEARCH":
        desk.search(int(args[0]))
    elif command == "GROUPS":
        desk.groups()
    elif command == "PAIR":
        desk.pair(int(args[0]))
    elif command == "DUPES":
        desk.dupes()
    elif command == "STATS":
        desk.stats()
    elif command == "REQUEST":
        desk.request(*args)
    elif command == "REVIEW":
        desk.review()
    elif command == "UNDO":
        desk.undo()
    elif command == "CODE":
        desk.code(*args)
    elif command == "LOG":
        desk.show_log()
    else:
        raise UnknownCommandError(f"unknown command {command}")


def main():
    if sys.stdin.isatty():
        print("Operation Denied: Please provide input query file(in plain text format)")
        return
    lines = sys.stdin.read().splitlines()
    try:
        count = int(lines[0])
    except (IndexError, ValueError):
        sys.stderr.write("Invalid input: first line must be the number of commands\n")
        return
    desk = Desk()
    for line in lines[1:count + 1]:
        if not line.strip():
            continue
        try:
            process_command(desk, line)
        except DeskError as err:
            show("ERROR:", err)
        except (TypeError, ValueError, IndexError):
            sys.stderr.write(f"Malformed command skipped: {line}\n")


if __name__ == "__main__":
    main()
