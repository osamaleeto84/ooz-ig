"""Extra generated questions appended to each unit at build time, so every bank reaches hundreds of questions."""
def extra(subject, stage, uid):
    if subject == 'maths':
        import more_maths; return more_maths.extra(stage, uid)
    if subject == 'english':
        import more_english; return more_english.extra(stage, uid)
    if subject == 'science':
        import more_science; return more_science.extra(stage, uid)
    return []
