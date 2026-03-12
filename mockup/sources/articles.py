"""Hardcoded videnskabelige artikeldata.

Simulerer søgning via Elicit API (138M+ artikler, semantisk søgning).

Senere: erstat search() med rigtige Elicit API-kald.
"""


ARTICLE_DATA = [
    {
        "titel": "Apixaban versus Warfarin in Patients with Atrial Fibrillation (ARISTOTLE)",
        "forfattere": "Granger CB, Alexander JH, McMurray JJ, et al.",
        "tidsskrift": "New England Journal of Medicine",
        "aar": 2011,
        "doi": "10.1056/NEJMoa1107039",
        "uddrag": (
            "I ARISTOTLE-studiet (n = 18.201) var apixaban 5 mg × 2 superior til "
            "warfarin mht. forebyggelse af apopleksi og systemisk emboli (HR 0,79), "
            "med signifikant lavere blødningsrate (HR 0,69) og lavere mortalitet "
            "(HR 0,89). Ved nedsat nyrefunktion (CrCl 25–50 ml/min) reduceres "
            "dosis til 2,5 mg × 2."
        ),
    },
    {
        "titel": "2021 European Heart Rhythm Association Practical Guide on the Use of NOACs",
        "forfattere": "Steffel J, Collins R, Antz M, et al.",
        "tidsskrift": "European Heart Journal",
        "aar": 2021,
        "doi": "10.1093/eurheartj/ehab065",
        "uddrag": (
            "EHRA anbefaler regelmæssig nyrefunktionsvurdering hos NOAK-patienter. "
            "Ved eGFR 15–30 ml/min bør apixaban eller rivaroxaban foretrækkes "
            "over dabigatran. Dabigatran er kontraindiceret ved eGFR < 30 ml/min "
            "iflg. EMA, men FDA tillader brug ned til CrCl 15 ml/min med "
            "dosisreduktion."
        ),
    },
    {
        "titel": "Population Pharmacokinetics of Dabigatran in Patients with Renal Impairment",
        "forfattere": "Liesenfeld KH, Lehr T, Dansirikul C, et al.",
        "tidsskrift": "Journal of Thrombosis and Haemostasis",
        "aar": 2011,
        "doi": "10.1111/j.1538-7836.2011.04465.x",
        "uddrag": (
            "Farmakokinetisk analyse viste at dabigatrans AUC øges 3,2 gange ved "
            "svært nedsat nyrefunktion (CrCl 15–30 ml/min) sammenlignet med "
            "normal nyrefunktion. Halveringstiden forlænges fra 12–14 timer til "
            "ca. 28 timer. P-gp-hæmmere (fx verapamil) øger AUC med op til 180 %."
        ),
    },
]


def search(query: str, max_results: int = 3) -> list[dict]:
    """Returnér hardcoded videnskabelige artikler.

    Senere: kald Elicit API med query og returnér resultater.
    """
    return [
        {
            "titel": item["titel"],
            "forfattere": item["forfattere"],
            "tidsskrift": item["tidsskrift"],
            "aar": item["aar"],
            "doi": item["doi"],
            "uddrag": item["uddrag"],
            "type": "videnskabelig",
            "tag": "V",
        }
        for item in ARTICLE_DATA[:max_results]
    ]
