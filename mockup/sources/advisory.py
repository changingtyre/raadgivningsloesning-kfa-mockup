"""Hardcoded tidligere rådgivningssvar (fiktive).

Simulerer søgning i Qdrant-collection 'klinisk_farmakologi'
med interne rådgivningssvar fra afdelingen.

Senere: erstat search() med Qdrant similarity search.
"""


ADVISORY_DATA = [
    {
        "titel": "Dabigatran dosisreduktion ved eGFR 28 — 81-årig med atrieflimren",
        "dato": "2024-04-12",
        "dokument_id": "MR-2024-0547",
        "kategori": "medicinrådgivning",
        "relevans": 0.941,
        "uddrag": (
            "Forespørgsel fra kardiologisk afd. vedr. 81-årig mand med "
            "atrieflimren og eGFR 28 ml/min i behandling med dabigatran "
            "150 mg × 2.\n\n"
            "Vurdering: eGFR < 30 ml/min. Iflg. EMA SmPC er dabigatran "
            "kontraindiceret ved CrCl < 30 ml/min. Anbefaler skift til "
            "apixaban 2,5 mg × 2 (opfylder 2 af 3 dosisreduktionskriterier: "
            "alder ≥ 80 og kreatinin ≥ 133 µmol/l).\n\n"
            "Anbefaling: Seponer dabigatran, opstart apixaban 2,5 mg × 2. "
            "Kontrol af nyrefunktion om 3 mdr."
        ),
    },
    {
        "titel": "NOAK-valg ved svær nyreinsufficiens — 74-årig kvinde",
        "dato": "2024-01-15",
        "dokument_id": "MR-2024-0038",
        "kategori": "medicinrådgivning",
        "relevans": 0.872,
        "uddrag": (
            "Forespørgsel fra nefrologisk afd. vedr. 74-årig kvinde med "
            "eGFR 22 ml/min, atrieflimren og CHA₂DS₂-VASc 5.\n\n"
            "Vurdering: Ved eGFR < 25 ml/min er evidensen for NOAK begrænset. "
            "Apixaban 2,5 mg × 2 har bedst dokumentation ved svært nedsat "
            "nyrefunktion (ARISTOTLE subanalyse). Dabigatran og edoxaban "
            "frarådes. Rivaroxaban har utilstrækkelige data.\n\n"
            "Anbefaling: Apixaban 2,5 mg × 2 foretrækkes. Alternativt "
            "warfarin med INR 2–3 under tæt monitorering."
        ),
    },
    {
        "titel": "Dabigatran + verapamil — blødningsrisiko hos 68-årig",
        "dato": "2023-11-03",
        "dokument_id": "MR-2023-1842",
        "kategori": "interaktionsrådgivning",
        "relevans": 0.743,
        "uddrag": (
            "Forespørgsel fra almen praksis vedr. 68-årig mand i behandling "
            "med dabigatran 150 mg × 2 og nytilkommet verapamil 240 mg × 1 "
            "pga. supraventrikulær takykardi.\n\n"
            "Vurdering: Verapamil er P-gp-hæmmer og øger dabigatrans "
            "biotilgængelighed med op til 180 %. Risiko for blødning er "
            "markant forhøjet.\n\n"
            "Anbefaling: Reducér dabigatran til 110 mg × 2. Indtagelse af "
            "dabigatran mindst 2 timer før verapamil. Alternativt skift "
            "til apixaban, som er mindre påvirket af P-gp-hæmning."
        ),
    },
]


def search(query: str, max_results: int = 3) -> list[dict]:
    """Returnér hardcoded rådgivningssvar.

    Senere: embed query med 'query: ' prefix og søg i Qdrant-collection
    'klinisk_farmakologi' med cosine similarity.
    """
    return [
        {
            "titel": item["titel"],
            "dato": item["dato"],
            "dokument_id": item["dokument_id"],
            "kategori": item["kategori"],
            "relevans": item["relevans"],
            "uddrag": item["uddrag"],
            "type": "rådgivning",
            "tag": "R",
        }
        for item in ADVISORY_DATA[:max_results]
    ]
