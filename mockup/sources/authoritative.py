"""Hardcoded autoritative website-data.

Simulerer søgning i en lokal Qdrant-collection med crawlede sider
fra pro.medicin.dk, EMA SmPC'er, interaktionsdatabasen.dk m.fl.

Senere: erstat search() med Qdrant similarity search.
"""


AUTHORITATIVE_DATA = [
    {
        "titel": "Dabigatran (Pradaxa) — pro.medicin.dk",
        "kilde": "pro.medicin.dk",
        "url": "https://pro.medicin.dk/Medicin/Praeparater/3829",
        "uddrag": (
            "Dabigatran elimineres primært renalt (ca. 80 %). "
            "Ved eGFR 30–50 ml/min: overvej dosisreduktion til 110 mg × 2 "
            "ved alder ≥ 80 år, legemsvægt < 60 kg eller samtidig P-gp-hæmmer. "
            "Ved eGFR 15–30 ml/min: dabigatran frarådes generelt. "
            "Ved eGFR < 15 ml/min: kontraindiceret."
        ),
    },
    {
        "titel": "Pradaxa SmPC — Sektion 4.2 Dosering",
        "kilde": "EMA (European Medicines Agency)",
        "url": "https://www.ema.europa.eu/en/documents/product-information/pradaxa-epar-product-information_da.pdf",
        "uddrag": (
            "Ældre (≥ 80 år): Den anbefalede daglige dosis er 220 mg (110 mg × 2). "
            "Nedsat nyrefunktion: Moderat (CrCl 30–50 ml/min) — dosisreduktion til "
            "220 mg dagligt bør overvejes hos patienter med høj blødningsrisiko. "
            "Svært nedsat (CrCl 15–30 ml/min) — brug frarådes. "
            "CrCl < 15 ml/min — kontraindiceret."
        ),
    },
    {
        "titel": "Dabigatran interaktioner — interaktionsdatabasen.dk",
        "kilde": "interaktionsdatabasen.dk",
        "url": "https://interaktionsdatabasen.dk/",
        "uddrag": (
            "Verapamil øger dabigatrans AUC med op til 180 % via P-gp-hæmning. "
            "Anbefaling: reducér dabigatran-dosis til 110 mg × 2 ved samtidig brug. "
            "Amiodaron øger AUC med ca. 50–60 % — overvej dosisreduktion. "
            "Stærke P-gp-induktorer (fx rifampicin) kan reducere effekten markant."
        ),
    },
]


def search(query: str, max_results: int = 3) -> list[dict]:
    """Returnér hardcoded autoritative resultater.

    Senere: embed query med 'query: ' prefix og søg i Qdrant-collection
    'autoritative_kilder' med cosine similarity.
    """
    return [
        {
            "titel": item["titel"],
            "kilde": item["kilde"],
            "url": item["url"],
            "uddrag": item["uddrag"],
            "type": "autoritativ",
            "tag": "A",
        }
        for item in AUTHORITATIVE_DATA[:max_results]
    ]
