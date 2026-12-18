import pytest

from lejaren.notation import Note, Part

from lejaren.notation._parse_parts import _parse_parts
from lejaren.notation._pad_with_empty_measures import _pad_with_empty_measures

try:
    from lejaren.notation._pad_with_empty_measures import _pad_with_empty_measures
except ImportError:
    from _pad_with_empty_measures import _pad_with_empty_measures


def test_pad_with_empty_measures_appends_empty_measures():
    timesig = [(4,4)]
    middle_c = Note(4,4,0)

    parts = [
        Part([middle_c for _ in range(4)], timesig),
        Part([middle_c for _ in range(3)], timesig),
    ]
    
    part_list = [{"staff_count": 1, "staves": parts}]

    result = _pad_with_empty_measures(part_list)

    assert result == 4


def test_pad_with_empty_measures_does_not_add_when_already_at_target():
    timesig = [(4,4)]
    middle_c = Note(4,4,0)

    parts = [
        Part([middle_c for _ in range(4)], timesig),
        Part([middle_c for _ in range(3)], timesig),
    ]
    
    part_list = [{"staff_count": 1, "staves": parts}]

    result = _pad_with_empty_measures(part_list)

    assert result == 4

def test_pad_with_empty_measures_handles_empty_input():
    timesig = [(4,4)]
    middle_c = Note(4,4,0)

    parts = [
        Part([middle_c for _ in range(4)], timesig),
        Part([], timesig),
    ]
    
    part_list = [{"staff_count": 1, "staves": parts}]

    result = _pad_with_empty_measures(part_list)

    assert result == 4
