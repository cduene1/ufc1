def predict_fights(fight):
    return {
        "winner": fight['fighter1'],
        "TKO": 55,
        "SUB": 25,
        "DEC": 20,
        "summary": "Fighter 1 has superior striking and takedown defense."
    }