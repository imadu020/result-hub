# Result Hub — past papers data.
# RULE: a paper is listed ONLY when it comes from the board's own official
# site (or an official board publication). `file` is a local copy hosted in
# assets/papers/ (downloaded from the official source in `source`), or ""
# with `source` pointing at the official page where the board publishes it.
# Slots we could not source from an official/public source are listed in
# UNSOURCED with NO file — honestly, never fabricated.
# fields: board, level, class, subject, year, session, file, source

PAPERS = []

# Honest open slots: organised and waiting for officially published papers.
UNSOURCED = [
    ("FBISE (Federal Board)", "SSC", "Class 9 & 10", "All subjects", "Boards publish papers on their official sites at different times; FBISE papers are added here only from fbise.edu.pk itself."),
    ("BISE Lahore", "SSC & HSSC", "Class 9–12", "All subjects", "Added only when sourced from the board's official site — no third-party scans."),
    ("BISE Karachi (BIEK / BSEK)", "SSC & HSSC", "Class 9–12", "All subjects", "Added only when sourced from the boards' official sites."),
    ("All other BISE boards", "SSC & HSSC", "Class 9–12", "All subjects", "The library grows board by board as official papers are verified — request a board on the About page route and it moves up the queue."),
]
