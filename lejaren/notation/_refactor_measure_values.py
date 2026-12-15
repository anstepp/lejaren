from copy import deepcopy

import lejaren.log.log as logger
log = logger.get_logger()

from .measure import Measure
from .beat import Beat

def _refactor_measure_values(measure: Measure) -> Measure:
    altered_measure = deepcopy(measure)
    if measure.measure_factor == 1:
        log.info("Measure factor = 1")
        pass
    elif measure.measure_factor < 1:
        mult = measure.measure_factor / 1
        altered_measure.measure_factor = 1
        #multiply ALL rests/notes by mult
        for beat in altered_measure.beats:
            for note in beat.notes:
                note.dur = note.dur * mult
    elif measure.measure_factor > 1:
        div = measure.measure_factor
        altered_measure.measure_factor = 1
        # divide ALL rests/notes by div
        for beat in altered_measure.beats:
            for note in beat.notes:
                note.dur = note.dur / div
    else:
        log.critical(f"Measure Factor not a value, is {type(measure.measure_factor)}")

    return altered_measure