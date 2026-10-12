import streamlit as st
import pandas as pd
import os
import json
import hashlib
from datetime import date, datetime, timedelta

st.set_page_config(page_title="Walter Meier – Zeiterfassung", page_icon=None, layout="centered")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Barlow:wght@900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .wm-header {
        background: linear-gradient(to right, #C4D600 40%, #ffffff 100%);
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        overflow: hidden;
        position: relative;
    }
    .wm-header-left {
        display: flex;
        flex-direction: column;
        gap: 2px;
        z-index: 1;
    }
    .wm-logo {
        font-family: 'Barlow', 'Arial Black', sans-serif;
        font-size: 2rem;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 3px;
        text-transform: uppercase;
        text-shadow: 0 1px 3px rgba(0,0,0,0.1);
        line-height: 1;
        transform: scaleX(1.15);
        transform-origin: left;
        display: inline-block;
    }
    .wm-subtitle {
        color: rgba(255,255,255,0.8);
        font-size: 0.72rem;
        font-weight: 500;
        letter-spacing: 1px;
        margin-top: 3px;
        font-style: italic;
    }
    .wm-shapes {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    h1 { color: #1a1a1a !important; font-weight: 800 !important; }
    h2, h3 { color: #1a1a1a !important; font-weight: 700 !important; }

    div[data-testid="stButton"] button,
    div[data-testid="stFormSubmitButton"] button {
        background-color: #C4D600 !important;
        color: #1a1a1a !important;
        border: none !important;
        font-weight: 700 !important;
        border-radius: 4px !important;
    }
    div[data-testid="stButton"] button:hover,
    div[data-testid="stFormSubmitButton"] button:hover {
        background-color: #a8b800 !important;
        color: #1a1a1a !important;
    }

    div.stDownloadButton > button {
        background-color: #1a1a1a !important;
        color: #C4D600 !important;
        border: 2px solid #C4D600 !important;
        border-radius: 4px !important;
        font-weight: 600 !important;
    }
    div.stDownloadButton > button:hover {
        background-color: #333 !important;
    }

    div[data-testid="stTabs"] button[role="tab"],
    div[data-testid="stTabs"] button[role="tab"] span,
    div[data-testid="stTabs"] button[role="tab"] p {
        color: #C4D600 !important;
        font-weight: 500 !important;
    }
    div[data-testid="stTabs"] button[role="tab"][aria-selected="true"],
    div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] span,
    div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] p {
        color: #C4D600 !important;
        border-bottom-color: #C4D600 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stMetric"] {
        background: #f9fbe7;
        border-left: 4px solid #C4D600;
        border-radius: 4px;
        padding: 0.75rem 1rem;
    }
    div[data-testid="stMetricLabel"] { color: #555 !important; font-weight: 600 !important; }
    div[data-testid="stMetricValue"] { color: #1a1a1a !important; font-weight: 800 !important; }

    div[data-testid="stExpander"] {
        border: 1px solid #e0e0e0 !important;
        border-radius: 4px !important;
        border-left: 3px solid #C4D600 !important;
    }

    div[data-testid="stAlert"] { border-radius: 4px !important; }
    div[data-testid="stForm"] { border: none; padding: 0; }

    input[type="text"], input[type="email"], input[type="number"],
    input[type="password"], textarea {
        border: 1.5px solid #d0d0d0 !important;
        border-radius: 4px !important;
        font-family: 'Inter', sans-serif !important;
        transition: border-color 0.15s !important;
    }
    input:focus, textarea:focus {
        border-color: #C4D600 !important;
        box-shadow: 0 0 0 2px rgba(196,214,0,0.18) !important;
        outline: none !important;
    }

    button[data-testid="stNumberInputStepUp"],
    button[data-testid="stNumberInputStepDown"] {
        background-color: transparent !important;
        color: #C4D600 !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        padding: 0 4px !important;
        font-size: 0.8rem !important;
        min-width: unset !important;
        width: auto !important;
        font-weight: 400 !important;
    }
    button[data-testid="stNumberInputStepUp"]:hover,
    button[data-testid="stNumberInputStepDown"]:hover {
        background-color: transparent !important;
        color: #a8b800 !important;
    }

    div[data-baseweb="select"] > div {
        border: 1.5px solid #d0d0d0 !important;
        border-radius: 4px !important;
        font-family: 'Inter', sans-serif !important;
    }
    div[data-baseweb="select"] > div:focus-within {
        border-color: #C4D600 !important;
        box-shadow: 0 0 0 2px rgba(196,214,0,0.18) !important;
    }

    div[data-testid="stDateInput"] input {
        border: 1.5px solid #d0d0d0 !important;
        border-radius: 4px !important;
    }
    div[data-testid="stDateInput"] input:focus {
        border-color: #C4D600 !important;
        box-shadow: 0 0 0 2px rgba(196,214,0,0.18) !important;
    }

    label[data-testid="stWidgetLabel"] p,
    div[data-testid="stWidgetLabel"] p {
        font-weight: 600 !important;
        font-size: 0.78rem !important;
        color: #444 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }

    .wm-footer {
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 2px solid #C4D600;
        text-align: center;
        font-size: 0.75rem;
        color: #aaa;
    }
    .wm-footer strong { color: #1a1a1a; }

    .role-badge {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 3px;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .role-admin { background: #C4D600; color: #1a1a1a; }
    .role-user  { background: #e0e0e0; color: #555; }
</style>

<div class="wm-header">
  <div class="wm-header-left">
    <div class="wm-logo">WALTER MEIER</div>
    <div class="wm-subtitle">solutions that fit · Zeiterfassung</div>
  </div>
  <div class="wm-shapes">
    <svg width="36" height="48" viewBox="0 0 36 48" fill="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="8,0 36,6 28,48 0,42" fill="#C4D600"/>
    </svg>
    <svg width="30" height="48" viewBox="0 0 30 48" fill="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="30,0 30,48 0,48 7,18" fill="#C4D600"/>
    </svg>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Dateien ───────────────────────────────────────────────────────────────────
ENTRIES_FILE    = "zeiterfassung_eintraege.csv"
KATEGORIEN_FILE = "zeiterfassung_kategorien.json"
PASSWORDS_FILE  = "zeiterfassung_passwords.json"

ENTRY_COLS = ["id", "person", "kategorie", "datum", "start", "ende", "stunden", "notiz", "erfasst_am"]
DEFAULT_KATEGORIEN = ["Meeting", "Workshop", "Projekttask"]
ADMIN_USER = "Thomas Wicki"


def load_entries() -> pd.DataFrame:
    if os.path.exists(ENTRIES_FILE):
        df = pd.read_csv(ENTRIES_FILE, dtype=str)
        if "projekt" in df.columns and "kategorie" not in df.columns:
            df = df.rename(columns={"projekt": "kategorie"})
        for c in ENTRY_COLS:
            if c not in df.columns:
                df[c] = ""
        return df[ENTRY_COLS]
    return pd.DataFrame(columns=ENTRY_COLS)


def save_entries(df: pd.DataFrame):
    df.to_csv(ENTRIES_FILE, index=False)


def load_kategorien() -> list:
    if os.path.exists(KATEGORIEN_FILE):
        with open(KATEGORIEN_FILE) as f:
            return json.load(f)
    old = "zeiterfassung_projekte.json"
    if os.path.exists(old):
        with open(old) as f:
            return json.load(f)
    return DEFAULT_KATEGORIEN.copy()


def save_kategorien(kategorien: list):
    with open(KATEGORIEN_FILE, "w") as f:
        json.dump(kategorien, f)


def load_passwords() -> dict:
    if os.path.exists(PASSWORDS_FILE):
        with open(PASSWORDS_FILE) as f:
            return json.load(f)
    return {}


def save_passwords(passwords: dict):
    with open(PASSWORDS_FILE, "w") as f:
        json.dump(passwords, f)


def hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def is_admin(name: str) -> bool:
    return name.lower() == ADMIN_USER.lower()


def next_id(df: pd.DataFrame) -> str:
    if df.empty:
        return "1"
    return str(int(df["id"].astype(int).max()) + 1)


def float_to_hhmm(h: float) -> str:
    hours = int(h)
    minutes = round((h - hours) * 60)
    return f"{hours}h {minutes:02d}m"


# ── Session state ─────────────────────────────────────────────────────────────
for key, default in [("person", ""), ("authenticated", False)]:
    if key not in st.session_state:
        st.session_state[key] = default

# ── Login ─────────────────────────────────────────────────────────────────────
st.title("Zeiterfassung")

if not st.session_state.person or not st.session_state.authenticated:
    passwords = load_passwords()

    with st.form("login_form"):
        st.markdown("**Anmelden**")
        name_input = st.text_input("Name", placeholder="Max Mustermann")
        pw_input   = st.text_input("Passwort", type="password")
        submitted  = st.form_submit_button("[ > ] Anmelden", use_container_width=True)

    if submitted:
        name = name_input.strip()
        pw   = pw_input.strip()
        if not name:
            st.error("Bitte Namen eingeben.")
        elif not pw:
            st.error("Bitte Passwort eingeben.")
        elif name not in passwords:
            passwords[name] = hash_pw(pw)
            save_passwords(passwords)
            st.session_state.person = name
            st.session_state.authenticated = True
            st.success(f"Willkommen {name}! Passwort wurde gesetzt.")
            st.rerun()
        elif passwords[name] == hash_pw(pw):
            st.session_state.person = name
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Falsches Passwort.")

    st.caption("Erster Login: Passwort wird automatisch gesetzt.")
    st.stop()

person     = st.session_state.person
admin      = is_admin(person)
kategorien = load_kategorien()

col_title, col_logout = st.columns([6, 1])
badge = f'<span class="role-badge role-{"admin" if admin else "user"}">{"Admin" if admin else "User"}</span>'
col_title.markdown(f"Eingeloggt als **{person}** {badge}", unsafe_allow_html=True)
if col_logout.button("Logout"):
    st.session_state.person = ""
    st.session_state.authenticated = False
    st.rerun()

# ── Tabs ──────────────────────────────────────────────────────────────────────
if admin:
    tab_new, tab_my, tab_overview, tab_kat = st.tabs([
        "Zeit erfassen",
        "Meine Einträge",
        "Auswertung",
        "Kategorien"
    ])
else:
    tab_new, tab_my, tab_kat = st.tabs([
        "Zeit erfassen",
        "Meine Einträge",
        "Kategorien"
    ])
    tab_overview = None

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 – ZEIT ERFASSEN
# ══════════════════════════════════════════════════════════════════════════════
with tab_new:
    st.subheader("Neue Zeit erfassen")

    with st.form("new_entry", clear_on_submit=True):
        kategorie = st.selectbox("Kategorie *", kategorien)
        datum     = st.date_input("Datum *", value=date.today())

        col1, col2 = st.columns(2)
        start_h = col1.number_input("Start – Stunde", min_value=0, max_value=23, value=8)
        start_m = col1.number_input("Start – Minute", min_value=0, max_value=59, value=0, step=15)
        ende_h  = col2.number_input("Ende – Stunde",  min_value=0, max_value=23, value=17)
        ende_m  = col2.number_input("Ende – Minute",  min_value=0, max_value=59, value=0, step=15)

        notiz     = st.text_input("Notiz (optional)", placeholder="Was habe ich gemacht?")
        submitted = st.form_submit_button("[ + ] Zeit speichern", use_container_width=True)

    if submitted:
        start_str = f"{start_h:02d}:{start_m:02d}"
        ende_str  = f"{ende_h:02d}:{ende_m:02d}"
        start_dt  = datetime.strptime(start_str, "%H:%M")
        ende_dt   = datetime.strptime(ende_str,  "%H:%M")

        if ende_dt <= start_dt:
            st.error("Endzeit muss nach der Startzeit liegen.")
        else:
            diff = (ende_dt - start_dt).seconds / 3600
            df = load_entries()
            new_row = {
                "id":         next_id(df),
                "person":     person,
                "kategorie":  kategorie,
                "datum":      datum.isoformat(),
                "start":      start_str,
                "ende":       ende_str,
                "stunden":    f"{diff:.2f}",
                "notiz":      notiz.strip(),
                "erfasst_am": datetime.now().strftime("%d.%m.%Y %H:%M")
            }
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            save_entries(df)
            st.success(f"[ok] {float_to_hhmm(diff)} auf **{kategorie}** gespeichert!")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 – MEINE EINTRÄGE
# ══════════════════════════════════════════════════════════════════════════════
with tab_my:
    st.subheader(f"Einträge von {person}")
    df   = load_entries()
    mine = df[df["person"] == person].copy()

    if mine.empty:
        st.info("Noch keine Einträge.")
    else:
        mine["stunden_num"] = pd.to_numeric(mine["stunden"], errors="coerce").fillna(0)
        total = mine["stunden_num"].sum()

        col_a, col_b = st.columns(2)
        col_a.metric("Total Stunden", float_to_hhmm(total))
        col_b.metric("Anzahl Einträge", len(mine))

        st.markdown("---")

        filter_kat = st.selectbox("Kategorie filtern", ["Alle"] + sorted(mine["kategorie"].unique().tolist()), key="my_filter")
        if filter_kat != "Alle":
            mine = mine[mine["kategorie"] == filter_kat]

        for _, row in mine.sort_values("datum", ascending=False).iterrows():
            h = float(row["stunden"])
            with st.expander(f"**{row['datum']}** · {row['kategorie']} · {float_to_hhmm(h)}", expanded=False):
                st.write(f"**Zeit:** {row['start']} – {row['ende']}")
                st.write(f"**Kategorie:** {row['kategorie']}")
                if row["notiz"]:
                    st.write(f"**Notiz:** {row['notiz']}")
                st.caption(f"Erfasst am {row['erfasst_am']}")
                if st.button("[ x ] Löschen", key=f"del_{row['id']}"):
                    df_all = load_entries()
                    df_all = df_all[df_all["id"] != row["id"]]
                    save_entries(df_all)
                    st.success("Eintrag gelöscht.")
                    st.rerun()

        st.markdown("---")
        export = mine[["datum","kategorie","start","ende","stunden","notiz"]].copy()
        export.columns = ["Datum","Kategorie","Start","Ende","Stunden","Notiz"]
        csv = export.to_csv(index=False, sep=";").encode("utf-8-sig")
        st.download_button("[ v ] Meine Einträge exportieren (CSV)", csv,
                           f"zeit_{person}_{date.today()}.csv", "text/csv")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 – AUSWERTUNG (nur Admin)
# ══════════════════════════════════════════════════════════════════════════════
if admin and tab_overview is not None:
    with tab_overview:
        st.subheader("Auswertung – alle Personen")
        df = load_entries()

        if df.empty:
            st.info("Noch keine Einträge vorhanden.")
        else:
            df["stunden_num"] = pd.to_numeric(df["stunden"], errors="coerce").fillna(0)
            df["datum_dt"]    = pd.to_datetime(df["datum"], errors="coerce")
            df["monat"]       = df["datum_dt"].dt.to_period("M").astype(str)

            col_f1, col_f2 = st.columns(2)
            date_from = col_f1.date_input("Von", value=date.today() - timedelta(days=90))
            date_to   = col_f2.date_input("Bis", value=date.today())

            mask     = (df["datum_dt"].dt.date >= date_from) & (df["datum_dt"].dt.date <= date_to)
            filtered = df[mask].copy()

            if filtered.empty:
                st.info("Keine Einträge im gewählten Zeitraum.")
            else:
                st.metric("Total Stunden im Zeitraum", float_to_hhmm(filtered["stunden_num"].sum()))
                st.markdown("---")

                st.markdown("#### Stunden pro Kategorie (gesamt)")
                kat_sum = (
                    filtered.groupby("kategorie")["stunden_num"]
                    .sum().reset_index()
                    .rename(columns={"stunden_num": "Stunden"})
                    .sort_values("Stunden", ascending=False)
                )
                kat_sum["Formatiert"] = kat_sum["Stunden"].apply(float_to_hhmm)
                kat_sum["Anteil %"]   = (kat_sum["Stunden"] / kat_sum["Stunden"].sum() * 100).round(1)
                st.dataframe(
                    kat_sum[["kategorie","Formatiert","Anteil %"]].rename(columns={"kategorie":"Kategorie"}),
                    use_container_width=True, hide_index=True
                )
                st.bar_chart(kat_sum.set_index("kategorie")["Stunden"], color="#C4D600")

                st.markdown("---")

                st.markdown("#### Stunden pro Kategorie pro Monat")
                monat_kat = (
                    filtered.groupby(["monat","kategorie"])["stunden_num"]
                    .sum().unstack(fill_value=0).round(2)
                )
                monat_kat.index.name = "Monat"
                st.dataframe(monat_kat, use_container_width=True)

                monat_total = filtered.groupby("monat")["stunden_num"].sum().reset_index()
                monat_total.columns = ["Monat","Stunden"]
                st.bar_chart(monat_total.set_index("Monat")["Stunden"], color="#C4D600")

                st.markdown("---")

                st.markdown("#### Stunden pro Person & Kategorie")
                pivot = (
                    filtered.groupby(["person","kategorie"])["stunden_num"]
                    .sum().unstack(fill_value=0).round(2)
                )
                pivot.index.name = "Person"
                st.dataframe(pivot, use_container_width=True)

                st.markdown("---")
                export_all = filtered[["datum","person","kategorie","start","ende","stunden","notiz"]].copy()
                export_all.columns = ["Datum","Person","Kategorie","Start","Ende","Stunden","Notiz"]
                csv_all = export_all.to_csv(index=False, sep=";").encode("utf-8-sig")
                st.download_button("[ v ] Alle Einträge exportieren (CSV)", csv_all,
                                   f"zeiterfassung_export_{date.today()}.csv", "text/csv")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 – KATEGORIEN VERWALTEN
# ══════════════════════════════════════════════════════════════════════════════
with tab_kat:
    st.subheader("Kategorien verwalten")
    kategorien = load_kategorien()

    st.markdown("**Bestehende Kategorien:**")
    for k in kategorien:
        col_p, col_d = st.columns([4, 1])
        col_p.write(f"[ - ] {k}")
        if k not in DEFAULT_KATEGORIEN:
            if col_d.button("[ x ]", key=f"dkat_{k}", help=f"{k} löschen"):
                kategorien.remove(k)
                save_kategorien(kategorien)
                st.success(f"Kategorie '{k}' gelöscht.")
                st.rerun()

    st.markdown("---")
    st.markdown("**Neue Kategorie erstellen:**")
    with st.form("new_kat", clear_on_submit=True):
        new_kat = st.text_input("Kategoriename", placeholder="z.B. Kundenpräsentation")
        if st.form_submit_button("[ + ] Kategorie hinzufügen", use_container_width=True):
            if not new_kat.strip():
                st.error("Bitte einen Kategorienamen eingeben.")
            elif new_kat.strip() in kategorien:
                st.warning("Diese Kategorie existiert bereits.")
            else:
                kategorien.append(new_kat.strip())
                save_kategorien(kategorien)
                st.success(f"Kategorie '{new_kat.strip()}' erstellt!")
                st.rerun()

    if admin:
        st.markdown("---")
        st.markdown("**Admin: Benutzer verwalten**")
        passwords_admin = load_passwords()
        users = [u for u in passwords_admin.keys() if not is_admin(u)]
        if not users:
            st.info("Keine Benutzer vorhanden.")
        else:
            for u in users:
                col_u, col_del = st.columns([4, 1])
                col_u.write(f"[ - ] {u}")
                if col_del.button("[ x ]", key=f"duser_{u}", help=f"{u} löschen"):
                    st.session_state[f"confirm_del_{u}"] = True

                if st.session_state.get(f"confirm_del_{u}"):
                    st.warning(f"Benutzer **{u}** löschen?")
                    del_zeiten = st.checkbox(f"Auch alle Zeiteinträge von {u} löschen", key=f"delz_{u}", value=True)
                    col_ja, col_nein = st.columns(2)
                    if col_ja.button("[ ! ] Ja, löschen", key=f"ja_{u}"):
                        del passwords_admin[u]
                        save_passwords(passwords_admin)
                        if del_zeiten:
                            df_all = load_entries()
                            df_all = df_all[df_all["person"] != u]
                            save_entries(df_all)
                            st.success(f"Benutzer '{u}' und alle Einträge gelöscht.")
                        else:
                            st.success(f"Benutzer '{u}' gelöscht (Einträge behalten).")
                        st.session_state.pop(f"confirm_del_{u}", None)
                        st.rerun()
                    if col_nein.button("Abbrechen", key=f"nein_{u}"):
                        st.session_state.pop(f"confirm_del_{u}", None)
                        st.rerun()

        st.markdown("---")
        st.markdown("**Admin: Alle Zeiten zurücksetzen**")
        st.warning("Löscht alle Zeiteinträge aller Benutzer unwiderruflich.")
        if st.button("[ ! ] Alle Zeiten löschen"):
            st.session_state["confirm_reset"] = True

        if st.session_state.get("confirm_reset"):
            st.error("Wirklich alle Zeiteinträge aller Benutzer löschen? Diese Aktion kann nicht rückgängig gemacht werden.")
            col_r1, col_r2 = st.columns(2)
            if col_r1.button("[ ! ] Ja, alle löschen"):
                if os.path.exists(ENTRIES_FILE):
                    os.remove(ENTRIES_FILE)
                st.session_state.pop("confirm_reset", None)
                st.success("Alle Zeiteinträge wurden gelöscht.")
                st.rerun()
            if col_r2.button("Abbrechen", key="reset_nein"):
                st.session_state.pop("confirm_reset", None)
                st.rerun()

    st.markdown("---")
    st.markdown("**Passwort ändern:**")
    with st.form("change_pw", clear_on_submit=True):
        old_pw  = st.text_input("Aktuelles Passwort", type="password")
        new_pw  = st.text_input("Neues Passwort", type="password")
        new_pw2 = st.text_input("Neues Passwort bestätigen", type="password")
        if st.form_submit_button("[ > ] Passwort ändern", use_container_width=True):
            passwords = load_passwords()
            if passwords.get(person) != hash_pw(old_pw):
                st.error("Aktuelles Passwort falsch.")
            elif not new_pw:
                st.error("Neues Passwort darf nicht leer sein.")
            elif new_pw != new_pw2:
                st.error("Passwörter stimmen nicht überein.")
            else:
                passwords[person] = hash_pw(new_pw)
                save_passwords(passwords)
                st.success("Passwort erfolgreich geändert.")

st.markdown('<div class="wm-footer"><strong>WALTER MEIER</strong> · Zeiterfassung</div>', unsafe_allow_html=True)
