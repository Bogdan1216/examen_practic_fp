def time_to_minutes(t):
    """
    Convert 'HH:MM' -> minutes since 00:00.
    Raises ValueError if format/range invalid.
    """
    if len(t) != 5:
        raise ValueError("Time must be HH:MM")
    if t[2] != ":":
        raise ValueError("Time must be HH:MM")

    hh_str = t[0:2]
    mm_str = t[3:5]

    if not (hh_str[0].isdigit() and hh_str[1].isdigit() and mm_str[0].isdigit() and mm_str[1].isdigit()):
        raise ValueError("Time must contain digits")

    hh = int(hh_str)
    mm = int(mm_str)

    if hh < 0 or hh > 23:
        raise ValueError("Hour must be 00..23")
    if mm < 0 or mm > 59:
        raise ValueError("Minute must be 00..59")

    return hh * 60 + mm


def minutes_to_time(m):
    """
    Convert minutes (0..1439) -> 'HH:MM'
    """
    hh = m // 60
    mm = m % 60

    hh_s = str(hh)
    if hh < 10:
        hh_s = "0" + hh_s
    mm_s = str(mm)
    if mm < 10:
        mm_s = "0" + mm_s

    return hh_s + ":" + mm_s
