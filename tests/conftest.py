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
    target_dir = Path("tests/output")
    if target_dir.exists():
        for item in target_dir.iterdir():
            if item.is_dir():
                shutil.rmtree(item)
            else:
                item.unlink()

@pytest.fixture(scope='function')
def sample_files():
    sample_files = [                  
                "test_files/test_treble_middle_c_full_score.musicxml",
                "test_files/test_treble_middle_c.mxl",       
                "test_files/test_treble_middle_c_full_score.mxl",
                "test_files/test_treble_middle_c.musicxml"
                ]
    return sample_files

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

@pytest.fixture
def xml_file_list():
    file_list = [f'tests/test_files/{f.name}' for f in Path('tests/test_files').iterdir() if f.is_file()]
    file_list = [item for item in file_list if item != "tests/test_files/.DS_Store"]
    return file_list

@pytest.fixture
def fj_pitches():
    fj_pitches = [0, 2, 4, 0, 0, 2, 4, 0, 4, 5, 7, 4, 5, 7, 7, 9, 7, 5, 4, 0, 7, 9, 7, 5, 4, 0, 0, -5, 0, 0, -5, 0]
    return fj_pitches

@pytest.fixture
def fj_durs():
    fj_durs = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 2, 4, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 4, 2, 2, 4]
    return fj_durs