from pyleetspeak import LeetSpeaker

MODE_MAP = {
    1: dict(mode="basic", change_prb=0.5, change_frq=0.3),
    2: dict(mode="intermediate", change_prb=0.6, change_frq=0.4),
    3: dict(mode="advanced", change_prb=0.7, change_frq=0.5),
    4: dict(mode="advanced", change_prb=0.85, change_frq=0.7),
    5: dict(mode="advanced", change_prb=1.0, change_frq=1.0),
}


def leetify(text, level):
    if level == 0:
        return text
    params = MODE_MAP[level]
    leeter = LeetSpeaker(**params, verbose=False)
    return leeter.text2leet(text)
