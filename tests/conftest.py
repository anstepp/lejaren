import pytest

import shutil
from pathlib import Path
import itertools

from lejaren.notation import Score, Part, Note, Rest, Chord

#Tempo Check Globals
# FIXME: Put insider larger fixture, so sharing is easier?
from lejaren.conversion.conversion_values import TicksForNotes, DefaultValues
tempos = [60, 72, 102, 120]
srs = [44100, 48000, 89000, 92000, 192000]

def pytest_sessionstart(session):
    target_dirs = [Path("tests/output"), Path("tests/test_files")]
    for target_dir in target_dirs:
        if target_dir.exists():
            for item in target_dir.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()

# conftest.py
FILE_ORDER = ["test_note.py", 
              "test_rest.py",
              "test_chord.py",
              "test_beat.py",
              "test_conversion_values.py",
              "test_measure.py",
              "test_part.py",
              "test_tempo.py",
              "test_pcset.py",
              "test_extract_range.py",
              "test_measure_beaming.py",
              "test_refactor_measure_values.py",
              "test_pad_with_empty_measures.py",
              "test_score.py",
              "test_from_etree.py",
              ]

def pytest_collection_modifyitems(session, config, items):
    items.sort(
        key=lambda item: (
            FILE_ORDER.index(item.path.name)
            if item.path.name in FILE_ORDER
            else len(FILE_ORDER)
        )
    )

@pytest.fixture(params=list(itertools.product(tempos, srs)))
def ticks(request):
    return TicksForNotes(request.param[0], request.param[1])

@pytest.fixture
def simple_test_note():
    test_middle_c = Note(4,4,0)
    return test_middle_c

@pytest.fixture
def single_time_sig():
    time_signature = (4,4)
    return time_signature

@pytest.fixture
def list_time_sig():
    time_signature = [(4,4)]
    return time_signature

@pytest.fixture
def simple_test_part(simple_test_note):
    time_signature = [(4,4)]
    simple_test_part = Part([simple_test_note], time_signature)
    return simple_test_part

@pytest.fixture
def simple_test_score(simple_test_note):
    time_signature = [(4,4)]
    simple_test_score = Score(Part([simple_test_note], time_signature))
    return simple_test_score

@pytest.fixture
def score_with_list_sig(simple_test_note, list_time_sig):
    simple_test_score = Score(Part([simple_test_note], list_time_sig))
    return simple_test_score

@pytest.fixture
def simple_score_with_singleton_sig(simple_test_note, single_time_sig):
    simple_test_score = Score(Part([simple_test_note], single_time_sig))
    return simple_test_score

@pytest.fixture
def notes_that_cause_duration_split():

    test_note_a = Note(4, 4, 4)
    test_note_b = Note(3, 3, 3)
    test_note_c = Note(6, 6, 6)
    test_rest = Rest(1)

    test_sig = [[3, 4]]
    test_list = [
        test_note_b,
        test_note_a,
        test_note_b,
        test_note_c,
        test_note_a,
        test_rest,
    ]

    return test_list, test_sig

@pytest.fixture(scope="session")
def xml_file_list():
    return []


@pytest.fixture
def fj_pitches():
    fj_pitches = [0, 2, 4, 0, 0, 2, 4, 0, 4, 5, 7, 4, 5, 7, 7, 9, 7, 5, 4, 0, 7, 9, 7, 5, 4, 0, 0, -5, 0, 0, -5, 0]
    return fj_pitches

@pytest.fixture
def fj_durs():
    fj_durs = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 2, 4, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 4, 2, 2, 4]
    return fj_durs