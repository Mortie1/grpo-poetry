from functools import cache

from src.phonetics.types import PhoneticAnalysis
from src.phonetics.dictionary import BASE_NUMBERS_ANALYSIS


def decompose_number(number: str) -> list[str]:
    assert len(number) < 4
    assert number.isdigit()

    if number in BASE_NUMBERS_ANALYSIS:
        return [number]

    if number.startswith("0"):
        return ["0"] + decompose_number(number[1:])

    result = []
    if len(number) == 3:
        result += [f'{number[0]}00']
        number = number[1:]
        if number[0] == '0':
            return result + [number[1]]
    if number in BASE_NUMBERS_ANALYSIS:
        return result + [number]
    return result + [f"{number[0]}0", number[1]]


@cache
def analyze_number(number: str) -> PhoneticAnalysis:
    components = decompose_number(number)
    rhyme_class = BASE_NUMBERS_ANALYSIS[components[-1]].rhyme_class

    def maybe_unstress(stress: int, component: str, is_last: bool):
        if component in {"0", "100"} and not is_last:
            return 0
        return stress

    return PhoneticAnalysis(
        tuple(
            maybe_unstress(stress, c, i == len(components) - 1)
            for i, c in enumerate(components)
            for stress in BASE_NUMBERS_ANALYSIS[c].stress
        ),
        rhyme_class,
    )


def analyze_line(line: str) -> PhoneticAnalysis:
    numbers = line.split()
    analyses = [analyze_number(n) for n in numbers]
    return PhoneticAnalysis(
        tuple(stress for a in analyses for stress in a.stress),
        analyses[-1].rhyme_class
    )
