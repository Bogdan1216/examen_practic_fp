def time_to_minutes(t):
    """
    Convert 'HH:MM' to minutes since 00:00.
    Raises ValueError for invalid format/range.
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
    Convert minutes since 00:00 (0..1439) to 'HH:MM'.
    """
    hh = m // 60
    mm = m % 60

    hh_str = str(hh)
    if hh < 10:
        hh_str = "0" + hh_str

    mm_str = str(mm)
    if mm < 10:
        mm_str = "0" + mm_str

    return hh_str + ":" + mm_str
