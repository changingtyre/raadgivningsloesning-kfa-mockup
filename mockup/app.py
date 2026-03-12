"""Variant C — Kombineret klinisk farmakologisk rådgivningsplatform.

Kør med:
    cd mockup
    streamlit run app.py

Eller:
    cd mockup
    python -m streamlit run app.py
"""

import re

import streamlit as st

from sources.authoritative import search as search_authoritative
from sources.articles import search as search_articles
from sources.advisory import search as search_advisory
from llm.synthesizer import synthesize

# ── Side-konfiguration ──────────────────────────────────────────────

st.set_page_config(
    page_title="Rådgivning i Klinisk Farmakologisk Afdeling",
    page_icon="🔬",
    layout="wide",
)

# ── Styling ─────────────────────────────────────────────────────────

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');

    .block-container { max-width: 1200px; padding-top: 2rem; }
    html, body, [class*="css"] { font-family: 'IBM Plex Sans', sans-serif; }

    /* ── Kilde-tags ── */
    .tag-a {
        background: #E6F0F8; color: #2C5F8A;
        padding: 3px 10px; border-radius: 12px;
        font-size: 0.75rem; font-weight: 600;
    }
    .tag-v {
        background: #FFF5E6; color: #9B6B2F;
        padding: 3px 10px; border-radius: 12px;
        font-size: 0.75rem; font-weight: 600;
    }
    .tag-r {
        background: #E8F5EE; color: #1B6B4A;
        padding: 3px 10px; border-radius: 12px;
        font-size: 0.75rem; font-weight: 600;
    }

    /* ── Relevans-badge ── */
    .relevans-badge {
        background: #E8F5EE; color: #1B6B4A;
        padding: 4px 12px; border-radius: 20px;
        font-size: 0.8rem; font-weight: 700;
        white-space: nowrap;
    }

    /* ── Caveat-bar ── */
    .caveat-bar {
        background: #FFF5E6; border: 1px solid #E8D5B0;
        border-radius: 10px; padding: 14px 18px;
        font-size: 0.8rem; color: #6B6860;
        margin-top: 20px;
    }

    /* ── Blåt søgefelt ── */
    input[type="text"], input[aria-label="Søg"] {
        border: 2px solid #2C5F8A !important;
        border-radius: 8px !important;
    }
    input[type="text"]:focus, input[aria-label="Søg"]:focus {
        border-color: #1B4F7A !important;
        box-shadow: 0 0 0 2px rgba(44, 95, 138, 0.2) !important;
    }
    div[data-baseweb="input"] {
        border-color: #2C5F8A !important;
    }

    /* ── Blå søgeknap ── */
    button[kind="primary"], .stButton > button[kind="primary"],
    button[data-testid="stBaseButton-primary"] {
        background-color: #2C5F8A !important;
        border-color: #2C5F8A !important;
    }
    button[kind="primary"]:hover, .stButton > button[kind="primary"]:hover,
    button[data-testid="stBaseButton-primary"]:hover {
        background-color: #1B4F7A !important;
        border-color: #1B4F7A !important;
    }

    /* ── Kolonne-overskrifter ── */
    .col-header {
        font-size: 1.3rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        padding-bottom: 10px;
        margin-bottom: 20px;
    }
    .col-header-left {
        color: #2C5F8A;
        border-bottom: 3px solid #2C5F8A;
    }
    .col-header-right {
        color: #1B6B4A;
        border-bottom: 3px solid #1B6B4A;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ──────────────────────────────────────────────────────────

st.markdown(
    "<h1 style='font-size: 1.6rem; margin-bottom: 0;'>"
    "Rådgivning i Klinisk Farmakologisk Afdeling på Bispebjerg Hospital"
    "</h1>"
    "<p style='color: #6B6860; font-size: 0.9rem; margin-top: 4px;'>"
    "Søg på tværs af autoritative kilder, videnskabelige artikler og "
    "tidligere rådgivningssvar"
    "</p>",
    unsafe_allow_html=True,
)

# ── Søgefelt ────────────────────────────────────────────────────────

query = st.text_input(
    "Søg",
    placeholder="Fx: dabigatran dosisreduktion nedsat nyrefunktion ældre",
    label_visibility="collapsed",
)

if st.button("Søg", type="primary", use_container_width=True) or query:
    if not query:
        st.info("Indtast en søgetekst ovenfor.")
        st.stop()

    # ── Hent resultater fra alle tre kilder ─────────────────────────

    auth_results = search_authoritative(query)
    article_results = search_articles(query)
    advisory_results = search_advisory(query)

    synthesis = synthesize(query, auth_results, article_results)

    # ── Overskrifter på linje ───────────────────────────────────────

    st.markdown(
        """<div style="display: grid; grid-template-columns: 3fr 2fr;
                       gap: 24px; align-items: end;">
            <div class="col-header col-header-left">
                Fagligt svar — autoritative + videnskabelige kilder
                (via Claude API)
            </div>
            <div class="col-header col-header-right">
                Tidligere rådgivningssvar til konsistenstjek
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    # ── To-panel layout ─────────────────────────────────────────────

    left_col, right_col = st.columns([3, 2])

    # ── VENSTRE PANEL: Syntetiseret svar + kilder ───────────────────

    with left_col:

        # AI-genereret fagligt svar
        st.markdown(synthesis)

        # Kopiér / download
        def markdown_to_plain(md: str) -> str:
            """Konvertér markdown til ren tekst til Word/Outlook."""
            text = md
            text = re.sub(r"#{1,6}\s+(.+)", r"\1", text)
            text = text.replace("**", "")
            text = re.sub(r"(?<!\n)\*([^*\n]+)\*", r"\1", text)
            text = re.sub(r"^- ", "• ", text, flags=re.MULTILINE)
            return text

        plain_text = markdown_to_plain(synthesis)

        with st.expander("Kopiér eller download svaret"):
            tab_plain, tab_md = st.tabs(
                ["Til Word / Outlook", "Markdown"]
            )
            with tab_plain:
                st.text_area(
                    "Markér alt (Ctrl+A) og kopiér (Ctrl+C)",
                    value=plain_text,
                    height=200,
                )
                st.download_button(
                    "Download som tekst",
                    data=plain_text,
                    file_name="fagligt_svar.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            with tab_md:
                st.text_area(
                    "Markér alt (Ctrl+A) og kopiér (Ctrl+C)",
                    value=synthesis,
                    height=200,
                )
                st.download_button(
                    "Download som markdown",
                    data=synthesis,
                    file_name="fagligt_svar.md",
                    mime="text/markdown",
                    use_container_width=True,
                )

        # ── Kildeliste ──────────────────────────────────────────────

        st.markdown("---")
        st.markdown(
            "<strong style='font-size: 1.1rem;'>Kilder</strong>",
            unsafe_allow_html=True,
        )

        # Autoritative kilder
        st.markdown(
            "<p style='font-size: 1.0rem; font-weight: 600; color: #2C5F8A; "
            "margin: 16px 0 8px;'>Autoritative (via vektordatabase)</p>",
            unsafe_allow_html=True,
        )
        for i, item in enumerate(auth_results, 1):
            with st.container(border=True):
                st.markdown(
                    f"<span class='tag-a'>A{i}</span> "
                    f"**{item['titel']}**  \n"
                    f"<span style='font-size:0.8rem;color:#6B6860;'>"
                    f"{item['kilde']}</span>  \n"
                    f"<a href='{item['url']}' target='_blank' "
                    f"style='font-size:0.75rem;color:#2C5F8A;'>"
                    f"{item['url']}</a>",
                    unsafe_allow_html=True,
                )
                with st.expander("Vis opsummering"):
                    st.write(item["uddrag"])

        # Videnskabelige artikler
        st.markdown(
            "<p style='font-size: 1.0rem; font-weight: 600; color: #9B6B2F; "
            "margin: 16px 0 8px;'>Videnskabelige (via Elicit API)</p>",
            unsafe_allow_html=True,
        )
        for i, item in enumerate(article_results, 1):
            doi_url = f"https://doi.org/{item['doi']}"
            with st.container(border=True):
                st.markdown(
                    f"<span class='tag-v'>V{i}</span> "
                    f"**{item['titel']}**  \n"
                    f"<span style='font-size:0.8rem;color:#6B6860;'>"
                    f"{item['forfattere']} — {item['tidsskrift']} "
                    f"({item['aar']})</span>  \n"
                    f"<a href='{doi_url}' target='_blank' "
                    f"style='font-size:0.75rem;color:#2C5F8A;'>"
                    f"{doi_url}</a>",
                    unsafe_allow_html=True,
                )
                with st.expander("Vis opsummering"):
                    st.write(item["uddrag"])

    # ── HØJRE PANEL: Tidligere rådgivningssvar ──────────────────────

    with right_col:
        for i, item in enumerate(advisory_results, 1):
            relevans_pct = f"{item['relevans']:.0%}"

            with st.container(border=True):
                st.markdown(
                    f"<div style='display:flex;justify-content:space-between;"
                    f"align-items:start;'><div>"
                    f"<span class='tag-r'>R{i}</span> "
                    f"<strong>{item['titel']}</strong>"
                    f"<p style='font-size:0.75rem;color:#6B6860;margin:4px 0 0;'>"
                    f"{item['dato']} · {item['dokument_id']} · "
                    f"{item['kategori']}</p>"
                    f"</div>"
                    f"<span class='relevans-badge'>{relevans_pct}</span>"
                    f"</div>"
                    f"<a href='#' style='font-size:0.75rem;color:#2C5F8A;"
                    f"display:inline-block;margin-top:8px;'>"
                    f"Gå til fuldt rådgivningssvar →</a>",
                    unsafe_allow_html=True,
                )
                with st.expander("Vis citat"):
                    st.markdown(
                        f"<p style='color:#1A1A18; font-style:italic;'>"
                        f"&ldquo;{item['uddrag']}&rdquo;</p>",
                        unsafe_allow_html=True,
                    )

    # ── Caveat-bar ──────────────────────────────────────────────────

    st.markdown(
        """<div class="caveat-bar">
            <strong>Bemærk:</strong> Venstre panel er AI-genereret og kan
            indeholde unøjagtigheder. Højre panel viser uddrag af faktiske
            tidligere rådgivninger. Klinisk skøn bør altid anlægges.
        </div>""",
        unsafe_allow_html=True,
    )
