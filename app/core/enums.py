import enum


class TaskStatus(str, enum.Enum):
    created = "created"
    in_progress = "in_progress"
    done = "done"
