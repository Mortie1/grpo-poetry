from dataclasses import dataclass


@dataclass
class PhoneticAnalysis:
    stress: tuple[int, ...]
    rhyme_class: str
