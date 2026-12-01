CSENGESI_IDOPONTOK = [
    (8, 0),
    (8, 45),
    (8, 55),
    (9, 40),
    (9, 50),
    (10, 35),
    (10, 45),
    (11, 30),
    (11, 40),
]


def cs_kovetkezo_csenges(ora, perc):
    megadott_perc = ora * 60 + perc

    for csenges_ora, csenges_perc in CSENGESI_IDOPONTOK:
        csenges_ideje = csenges_ora * 60 + csenges_perc

        if csenges_ideje >= megadott_perc:
            hatralevo_perc = csenges_ideje - megadott_perc
            return csenges_ora, csenges_perc, hatralevo_perc

    return None