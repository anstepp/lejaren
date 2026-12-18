import re

import pytest

from pathlib import Path
import xml.etree.ElementTree as ET

from lxml import etree

from lejaren.notation import Note, Part, Score, Chord

SINGLE_MEASURE = 1

def normalize_xml(filepath: str, ignore_xpaths: list[str]) -> str:
    parser = etree.XMLParser(remove_blank_text=True)
    tree = etree.parse(filepath, parser)
    root = tree.getroot()

    for elem in root.iter():
        elem.attrib.clear()

    for xpath in ignore_xpaths:
        for match in tree.xpath(xpath):
            if isinstance(match, etree._Element):
                # Remove matching element from its parent
                parent = match.getparent()
                if parent is not None:
                    parent.remove(match)
            elif match.is_attribute:
                # Remove matching attribute from its owner element
                match.getparent().attrib.pop(match.attrname, None)
                
    c14n_bytes = etree.tostring(tree, method="c14n")

    # 3. Re-parse and pretty-print so pytest produces a readable multi-line diff
    normalized_root = etree.fromstring(c14n_bytes, parser)
    return etree.tostring(normalized_root, pretty_print=True, encoding="unicode")


def test_time_sig_list(score_with_list_sig):
    assert score_with_list_sig

def test_time_sig_singleton(simple_score_with_singleton_sig):
    assert simple_score_with_singleton_sig

@pytest.mark.xfail
def test_xml_valid():

    schema_doc = etree.parse("musicxml-4.0/schema/musicxml.xsd")
    schema = etree.XMLSchema(schema_doc)

    xml_doc = etree.parse("data.xml")

    if schema.validate(xml_doc):
        print("Success: XML is fully valid.")
    else:
        print("Error: XML configuration violates schema definitions.")
        # Log precise errors
        for error in schema.error_log:
            print(f"Line {error.line}: {error.message}")

def test_whole_note_chord_in_XML():

    test_time_sig = [(4,4)]

    middle_c = Note(4, 4, 0)
    middle_e = Note(4, 4, 4)
    middle_g = Note(4, 4, 7)

    middle_c_major = Chord([middle_c, middle_e, middle_g])

    assert middle_c_major
    assert middle_c_major.dur == 4

    part_c = Part([middle_c], test_time_sig)
    part_e = Part([middle_e], test_time_sig)
    part_g = Part([middle_g], test_time_sig)
    part_chord = Part([middle_c_major], test_time_sig)

    part_list = [part_c, part_e, part_g, part_chord]

    for part in part_list:
        assert isinstance(part, Part)

    test_score = Score(part_list)
    assert isinstance(test_score, Score)

def test_fj_input_output(fj_durs, fj_pitches):
    tree = etree.parse("tests/test_files/test_score_fj.musicxml")
    root = tree.getroot()
    import pdb; pdb.set_trace()
    score = Score(tree)

    assert score._measure_count == 16

    score.convert_to_xml("tests/output/test_score_fj.musicxml")
    assert Path("tests/output/test_score_fj.musicxml").is_file()

    with open("tests/output/test_score_fj.musicxml", "rb") as f:
        tree = ET.parse(f)
        assert tree is not None
        root = tree.getroot()
        assert root is not None
        items = root.findall('.//measure')
        last_value = items[-1].get('number') if items else None
        assert last_value
        assert int(last_value) == 16

        for attributes in root.findall('attributes'):
            assert len(attributes) == 1

        for measure in root.findall('measure'):
            assert measure.find('divisions') == 1

        counter = 0
        for note in root.findall("note"):
            assert note.find("duration")
            assert note.find("duration").text == fj_durs[counter]
            assert note.find("octave")
            assert note.find("alter")
            if counter not in (27, 30):
                assert note.octave == 4
                assert note.pitch_class == fj_pitches[counter]
            else:
                assert note.octave == 3
                assert note.pitch_class == fj_pitches[counter] + 12
            counter =+ 1

@pytest.mark.xfail
def test_xml_parser(xml_file_list, subtests):
    ignores = [".//print", ".//work", ".//movement-title", ".//identification", ".//defaults", ".//part-name", ".//part-name-display", ".//credit", ".//score-instrument", ".//midi-instrument", ".//width", ".//default-x", ".//part-abbreviation", ".//part-abbreviation-display", ".//barline", ".//mode", ".//display-step", ".//display-octave"]
    for address in xml_file_list:
        with subtests.test():
            with open(address, "rb") as xml_file:
                tree = etree.parse(xml_file)
                root = tree.getroot()
                score = Score(tree)
                assert score
                sub_path = re.sub(r'test_files', 'output', address)
                score.convert_to_xml(sub_path)
                assert Path(sub_path)
                # Actual is input; expected is post-processing
                # Expected will be Green; actual
                actual = normalize_xml(address, ignores)
                expected = normalize_xml(sub_path, ignores)
            
                assert expected == actual

# def test_create_output_xml(xml_file_list):
#     for address in xml_file_list:
#         with open(address, "rb") as xml_file:
#             tree = etree.parse(xml_file)
#             root = tree.getroot()
#             score = Score(tree)
#             temp_address = re.sub(r'test_files', 'output', address)
#             temp_path = Path(temp_address)
#             score.convert_to_xml(temp_address)
#             assert temp_path.is_file()

@pytest.mark.xfail
def test_xml_input_as_file(xml_file_list):
    for address in xml_file_list:
        s = Score(address)
        assert s