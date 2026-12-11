def activity_at(t):
    if t<5:return .05
    if t<35:return .95
    if t<45:return .4
    if t<75:return 1.
    return .02
