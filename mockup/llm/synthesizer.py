"""LLM-syntese af svar fra autoritative og videnskabelige kilder.

Rådgivningssvar indgår IKKE i syntesen — de er sensitive og vises
kun som søgeresultater i højre panel.

Hardcoded svar nu — senere: kald Anthropic Claude API.
"""

SYSTEM_PROMPT = """\
Du er klinisk farmakolog.
Besvar spørgsmålet baseret på to kildetyper:
[A] Autoritative kilder — til dosering, kontraindikationer, interaktioner
[V] Videnskabelige artikler — til evidens, guidelines, farmakokinetik
Strukturer svaret med [A1], [V1] osv. som kildehenvisninger.
Sig tydeligt hvis kilderne er uenige.
Du har IKKE adgang til tidligere rådgivningssvar — referer aldrig til dem."""

HARDCODED_SYNTHESIS = """\
#### Dosering og kontraindikationer

Dabigatran elimineres primært renalt (ca. 80 %) [A1]. Dosisanbefalinger ved nedsat nyrefunktion:

- **eGFR 30–50 ml/min:** Overvej reduktion til 110 mg × 2 ved alder ≥ 80 år, vægt < 60 kg \
eller samtidig P-gp-hæmmer [A1][A2]
- **eGFR 15–30 ml/min:** Dabigatran frarådes (EMA) [A2]. Apixaban 2,5 mg × 2 foretrækkes \
baseret på ARISTOTLE (n = 18.201, HR 0,79 for apopleksi, HR 0,69 for blødning) [V1][V2]
- **eGFR < 15 ml/min:** Alle NOAK kontraindiceret — warfarin med INR 2–3 [A1][A2][V2]

#### Interaktionsrisiko

Verapamil øger dabigatrans AUC med op til 180 % via P-gp-hæmning [A3]. \
Farmakokinetisk analyse bekræfter at halveringstiden forlænges fra 12–14 til ca. 28 timer \
ved svært nedsat nyrefunktion [V3].

#### Samlet vurdering

**Kilderne er enige** om at dabigatran er uegnet ved eGFR < 30 ml/min og at \
apixaban 2,5 mg × 2 er det foretrukne alternativ. Ved samtidig P-gp-hæmmer \
(fx verapamil) bør dosis reduceres til 110 mg × 2 [A3][V3]."""


def synthesize(
    query: str,
    authoritative_results: list[dict],
    article_results: list[dict],
) -> str:
    """Generér et syntetiseret svar fra autoritative + videnskabelige kilder.

    Rådgivningssvar sendes IKKE til LLM'en — de er sensitive.

    Senere: byg context fra resultaterne og kald Claude API:

        from anthropic import Anthropic
        client = Anthropic()

        context = _build_context(authoritative_results, article_results)
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": f"{context}\\n\\nSpørgsmål: {query}"}],
        )
        return response.content[0].text
    """
    return HARDCODED_SYNTHESIS


def _build_context(
    authoritative: list[dict],
    articles: list[dict],
) -> str:
    """Byg kontekst-streng til LLM-prompten (kun eksterne kilder)."""
    sections = []

    sections.append("AUTORITATIVE KILDER:")
    for i, item in enumerate(authoritative, 1):
        sections.append(f"[A{i}] {item['titel']}\n{item['uddrag']}")

    sections.append("\nVIDENSKABELIGE ARTIKLER:")
    for i, item in enumerate(articles, 1):
        sections.append(
            f"[V{i}] {item['titel']} ({item.get('forfattere', '')}, "
            f"{item.get('aar', '')})\n{item['uddrag']}"
        )

    return "\n\n".join(sections)
