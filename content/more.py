FIRST = {"esl": "grammar", "computing": "prog", "digital": "citizen", "humanities": "people", "global": "research", "art": "elements", "music": "elements", "pe": "body", "wellbeing": "mindset"}
"""Extra generated questions appended to each unit at build time, so every bank reaches hundreds of questions."""
def extra(subject, stage, uid):
    if stage >= 11: return []  # AS & A Level banks are complete in their own modules
    if stage >= 7 and uid == FIRST.get(subject):
        import ls_extras; return ls_extras.extra(subject, stage)
    if subject == 'maths':
        import more_maths; return more_maths.extra(stage, uid)
    if subject == 'english':
        import more_english; return more_english.extra(stage, uid)
    if subject == 'science':
        import more_science; return more_science.extra(stage, uid)
    return []
