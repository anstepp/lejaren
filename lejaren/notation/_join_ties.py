from lejaren._types import NOTE_LIST

import lejaren.log.log as logger
log = logger.get_logger()

def _join_ties(note_list: NOTE_LIST) -> list:
    tie_attr_list = ("tie_start", "tie_end", "tie_continue")
    if len(note_list) < 2:
        log.warning(f"Joining Ties, note list len is {len(note_list)}, ergo wrapping in list")
        note_list = [note_list]
    for idx, note in enumerate(note_list[:-1]):
        if any(hasattr(note, attr) for attr in tie_attr_list):
            #Verify adjacent notes tied
            if ("tie_start" != True) and ("tie_continue" != True) and ("tie_end" != True):
                log.info("No Ties")
                pass
            elif "tie_start" == True:
                if hasattr(note_list[idx+1], "tie_continue"):
                    pass
                if hasattr(note_list[idx+1], "tie_end"):
                    pass
            elif "tie_end" == True:
                # This probably shouldn't happen! Test for it.
                log.warning("Check Tie End in Score _join_ties")
                pass
            elif "tie_continue" == True:
                # Might not be supposed to happen... test for it.
                log.warning("Check Tie Continue in _join_ties")
                pass
    return note_list