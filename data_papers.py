# Result Hub — past papers data.
# RULE: a paper is listed ONLY when it comes from the board's own official
# site. FBISE (Federal Board) does not run a year-by-year past-paper
# archive; it publishes official MODEL question papers + assessment
# frameworks at fbise.edu.pk/curriculum_model_paper.php — those are what
# is listed for FBISE, labelled as model papers, linked on the official
# site (the board's server refuses direct file downloads from here, so
# we link its own pages rather than hosting copies we could not verify).
# Slots we could not source from an official source are listed in
# UNSOURCED with NO file — honestly, never fabricated.
# fields: board, level, class, subject, year, session, file (local copy in
# assets/papers/, "" = read it on the official source), source

PAPERS = [
    dict(board="fbise", level="SSC", **{"class": "Class 10 (SSC-II)"}, subject="Education",
         year="Model paper", session="FBISE official model question paper", file="",
         source="https://fbise.edu.pk/Syllabus/SSC-II/Final Education Model paper SSC-II.pdf"),
    dict(board="fbise", level="SSC", **{"class": "Class 9 (SSC-I)"}, subject="General Mathematics",
         year="Model paper", session="FBISE official model question paper", file="",
         source="https://www.fbise.edu.pk/Syllabus/SSC-I/Final%20Model%20Paper%20SSC-I%20General%20Maths.pdf"),
    dict(board="fbise", level="HSSC", **{"class": "Class 11 (HSSC-I)"}, subject="Education",
         year="Model paper", session="FBISE official model question paper", file="",
         source="https://www.fbise.edu.pk/Syllabus/HSSC-I/Final Education Model paper HSSC-I.pdf"),
    dict(board="fbise", level="HSSC", **{"class": "Class 11 (HSSC-I)"}, subject="Chemistry",
         year="Model paper", session="Assessment framework + model question paper (Curriculum 2022-23)", file="",
         source="https://fbise.edu.pk/ModelPaper/2024New/chemistry/Final_Assessment_Framework_Model_Question_Paper_Chemistry_HSSC-I.pdf"),
    dict(board="fbise", level="SSC", **{"class": "SSC (composite)"}, subject="Physics — Practical Based Assessment",
         year="Model paper", session="PBA composite, Annual 2026 & onwards", file="",
         source="https://fbise.edu.pk/ModelPaper/2025/Practical%20Based%20Assessment%20Composite/Final%20Physics%20PBA%20SSC%20Merged.pdf"),
    dict(board="fbise", level="HSSC", **{"class": "Class 11 (HSSC-I)"}, subject="English",
         year="Model paper", session="FBISE official model paper / paper pattern", file="",
         source="https://www.fbise.edu.pk/Syllabus/HSSC-I/English Full Revised_2021.pdf"),
]

# Honest open slots: organised and waiting for officially published papers.
UNSOURCED = [
    ("BISE Lahore", "SSC & HSSC", "Class 9–12", "All subjects", "Added only when sourced from the board's official site — no third-party scans."),
    ("BISE Karachi (BIEK / BSEK)", "SSC & HSSC", "Class 9–12", "All subjects", "Added only when sourced from the boards' official sites."),
    ("Punjab, Sindh, KP, Balochistan & AJK boards", "SSC & HSSC", "Class 9–12", "All subjects", "Boards publish papers on their official sites at different times; a paper is added here only from the board's own site, never from a notes site."),
    ("Technical boards (PBTE / SBTE / KPBTE)", "Diploma", "DAE / DIT / D.Com", "All subjects", "Added only when sourced from the boards' official sites."),
]
