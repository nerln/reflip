"""What `reflip check` lists: hidden text can also be written in tag characters or hidden by direction controls."""
from reflip.transforms import unicode as uni


def test_tag_characters_and_direction_controls_are_listed_and_removed():
    hidden = "".join(chr(0xE0000 + ord(c)) for c in "hi")
    text = f"Plain{hidden} text \u202etxet\u202c here."
    found = uni.scan(text)
    assert sum(found.values()) == 4 and "RIGHT-TO-LEFT OVERRIDE" in found
    assert uni._clean_segment(text)[0] == "Plain text txet here."


def test_the_flag_of_scotland_is_a_flag():
    flag = "\U0001F3F4" + "".join(chr(0xE0000 + ord(c)) for c in "gbsct") + "\U000E007F"
    assert uni.scan(f"From {flag} with rain") == {}
    assert uni._clean_segment(flag)[0] == flag
    assert sum(uni.scan("a" + flag[1:]).values()) == 6
