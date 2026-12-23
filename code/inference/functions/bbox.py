# Decoder of the class names of the old Hangul recognizer ('U+1112U+1161' -> the character).
# Origin: functions/bbox.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: only decode_old_hangul is kept; its body is unchanged.
#
def decode_old_hangul(encode):
    if isinstance(encode, str):
        c1 = encode.split('U+')
        c2 = [chr(int(c, 16)) for c in c1 if c!='']
        return ''.join(c2)
    elif isinstance(encode, list):
        out = []
        for m in encode:
            c1 = m.split('U+')
            c2 = [chr(int(c, 16)) for c in c1 if c != '']
            out.append(''.join(c2))
        return out
