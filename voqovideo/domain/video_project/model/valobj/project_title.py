from dataclasses import dataclass


class InvalidProjectTitle(ValueError):
    """The title does not meet the project's naming rules."""


@dataclass(frozen=True, slots=True)
class ProjectTitle:
    value: str

    def __post_init__(self) -> None:
        title = self.value.strip()
        if not 1 <= len(title) <= 200:
            raise InvalidProjectTitle("Title must contain 1 to 200 characters after trimming.")
        object.__setattr__(self, "value", title)
