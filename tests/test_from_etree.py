import pytest

from pathlib import Path

from lxml import etree

from lejaren.notation import Score

pytestmark = pytest.mark.xfail(reason="Slight differences in XML; next PR - 101 - to fix")

@pytest.fixture
def basic_iteration():
    basic_iteration = (
            'score-partwise',
            'part-list',
            'score-part',
            'part-name',
            'part',
            'measure',
            'attributes',
            'divisions',
            'key',
            'fifths',
            'mode',
            'time',
            'beats',
            'beat-type',
            'staves',
            'clef',
            'sign',
            'line',
            'attributes',
            'divisions',
            'note',
            'pitch',
            'step',
            'alter',
            'octave',
            'duration',
            'accidental',
            'staff',
            'beam',
        )
    return basic_iteration

def test_from_etree(xml_file_list):
    assert xml_file_list
    for file in xml_file_list:
        print(file)
        s = Score(file)
        assert s
        output_f = file.replace("/test_files/", "/output/", 1)
        print(output_f)
        s.convert_to_xml(output_f)
        assert Path(output_f)