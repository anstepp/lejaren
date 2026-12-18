from lxml import etree
from decimal import Decimal

from .note import Note
from .rest import Rest
from .part import Part
from lejaren._constants import DIATONIC

from ._note_check import _note_check
from ._parse_parts import _parse_parts
from ._join_ties import _join_ties 

import lejaren.log.log as logger
log = logger.get_logger()

def _get_info_from_note(note, seeking_val: str, val_type: str):
    if not isinstance(note.findall(f'.//{seeking_val}'), list):
        warnstr = f"Note {seeking_val} not {val_type} is: {type(note.findall('.//{seeking_val}'))}"
        log.warning(warnstr)
        raise TypeError(warnstr)
    else:
        return note.findall(f'.//{seeking_val}')[0].text

def _from_etree(parts, time_signatures=[(4,4)]):

        #FIXME: Get away from findall...?
        part_list = []
        root = parts.getroot()
        divisions = 1
        note_contents = (('duration', int), ('step', float), ('octave', int), ('alter', str))
        part_note_list = []
        for part in root.iterchildren('part'):
            part_note_list.clear()
            for measure in part.iterchildren('measure'):
                log.info(repr(measure.findtext('attributes/divisions', default='')))

                if not measure.findtext('attributes/divisions', default='').strip():
                    if measure.get("number") == 1:
                        log.warning("First measure has no divisions; setting to 1")
                    else:
                        log.info(f"No division on imported measure {measure.get("number")} was {measure.findtext('attributes/divisions')}, using previous divisons: {divisions}")
                else:
                    new_div = int(measure.findtext('attributes/divisions', default=divisions))
                    log.info(f"New divisions set in measure: {measure.get("number")}, old divisions {divisions}, new: {new_div}")
                    divisions = 1
                if sum(1 for _ in measure.iterchildren(tag='note')) < 0:
                    warnstr = f"No notes in this measure, count is {sum(1 for _ in measure.iterchildren(tag='note'))}"
                    log.warning(warnstr)
                    raise ValueError(warnstr)
                else:
                    for note in measure.iterchildren('note'):
                        #import pdb; pdb.set_trace()
                        if _note_check(note):
                            get_dur = _get_info_from_note(note, 'duration', list)
                            dur = Decimal(str(get_dur)).quantize(Decimal("0.001"))
                            _, digits, exponent = dur.as_tuple()

                            after_decimal = max(0, -exponent)
                            before_decimal = max(1, len(digits) + exponent)  # Counts '0' in '0.1234' as 1 digit before decimal

                            if before_decimal > 3 or after_decimal > 3:
                                raise ValueError("Must have at most 4 digits before and 4 digits after the decimal point")
                            else:
                                if note.xpath('./rest[not(node())]'):
                                    log.info(f"Creating rest with dur: {int(dur/new_div)}")
                                    part_note_list.append(Rest(dur/new_div))
                                else:
                                    if not isinstance(note.findall('.//step'), list):
                                        warnstr = f"Note step list is: {type(note.findall('.//step'))}"
                                        log.warning(warnstr)
                                        raise TypeError(warnstr)
                                    elif (len(note.findall('.//step')) < 1):
                                        warnstr = f"Note step list has no values: {len(note.findall('.//step'))}"
                                        log.warning(warnstr)
                                        raise ValueError(warnstr)
                                    else:
                                        log.info(note.findall('.//step')[0].text)
                                        step = int(DIATONIC[note.findall('.//step')[0].text])
                                    if not isinstance(note.findall('.//octave'), list):
                                        raise TypeError(f"Note step not list is: {type(note.findall('.//octave'))}")
                                    else:
                                        octave = note.findall('.//octave')[0].text
                                    if not (note.findtext('.//alter', default=None)):
                                        log.info(f"No accidental text for alter value... setting to 0... was: {note.findtext('.//alter', default=None)}")
                                        alter = 0
                                        step += alter
                                        step = int(step)
                                    else:
                                        alter = float(note.findtext('.//alter', default=0))
                                        step += alter
                                    log.info(f"Appending note with dur: {dur/new_div}, octave: {octave}, step: {step}")
                                    part_note_list.append(Note(dur/new_div, int(octave), step))
                    #join notes
                    if len(part_note_list) > 1:
                        log.info(f"Joining Ties")
                        part_note_list = _join_ties(part_note_list)
                    else:
                        log.info(f"Note list is singleton; skipping joining ties")
            if ("tie_start" != True) and ("tie_continue" != True) and ("tie_end" != True):
                part_list.append(Part(part_note_list, time_signatures))
        parsed_parts = _parse_parts(part_list)
        if len(parsed_parts) > 0:
            return parsed_parts
        else:
            raise ValueError("No notes in part")