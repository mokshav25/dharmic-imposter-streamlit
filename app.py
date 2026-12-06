import random
import streamlit as st

st.set_page_config(page_title="Dharmic Imposter", page_icon="✦", layout="wide")

WORD_PAIRS = [
    [("Ahimsa", "Avoiding harm to living beings through thought, speech and action."), ("Jiv Daya", "Active compassion for living beings, such as caring for injured animals.")],
    [("Anekantavada", "The Jain teaching that reality has many aspects and can be understood from multiple viewpoints."), ("Syadvada", "A Jain method of qualifying a claim as true from a particular standpoint.")],
    [("Paryushan", "An eight-day Shvetambara Jain festival centered on reflection, restraint and spiritual practice."), ("Das Lakshan", "A ten-day Digambara Jain festival devoted to ten virtues, including forgiveness and self-restraint.")],
    [("Samayik", "A period of equanimity, often spent in meditation or quiet reflection."), ("Pratikraman", "A Jain practice of reflecting on conduct, acknowledging lapses and renewing one's resolve.")],
    [("Samvatsari", "The final day of Shvetambara Paryushan, when Jains ask for forgiveness."), ("Kshamavani", "A Digambara Jain observance associated with Das Lakshan, when Jains ask for forgiveness.")],
    [("Ekasana", "An austerity in which a person eats one meal in a single sitting."), ("Ayambil", "An austerity with one plain meal in a single sitting and restrictions on ingredients.")],
    [("Arihant", "An enlightened being who has overcome inner passions and attained complete knowledge."), ("Siddha", "A soul fully liberated from karma and the cycle of rebirth.")],
    [("Mahavira", "The 24th Tirthankara of the current Jain time cycle."), ("Parshvanatha", "The 23rd Tirthankara of the current Jain time cycle.")],
    [("Adinatha", "The first Tirthankara of the current Jain time cycle, also known as Rishabhanatha."), ("Neminatha", "The 22nd Tirthankara of the current Jain time cycle, also known as Arishtanemi.")],
    [("Acharya", "A Jain ascetic who leads and guides a monastic community."), ("Upadhyaya", "A Jain ascetic who teaches the scriptures.")],
    [("Sadhu", "A Jain monk who has renounced household life."), ("Sadhvi", "A Jain nun who has renounced household life.")],
    [("Shravak", "A Jain layman who follows Jain teachings while living as a householder."), ("Shravika", "A Jain laywoman who follows Jain teachings while living as a householder.")],
    [("Samvara", "The stopping of new karmic matter from flowing into the soul."), ("Nirjara", "The shedding of karma already bound to the soul.")],
    [("Asrava", "The inflow of karmic matter toward the soul."), ("Bandha", "The binding of karmic matter to the soul.")],
]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&display=swap');
.stApp{background:#271d32;color:#fff4e8;font-family:'DM Sans',sans-serif}
[data-testid="stHeader"]{background:rgba(32,23,40,.92)}
.block-container{max-width:1080px;padding-top:1.4rem;padding-bottom:2rem}
h1,h2,h3{font-family:'Playfair Display',Georgia,serif!important;color:#fff4e8!important}
.eyebrow{color:#f6bf78;font-size:.82rem;font-weight:700;letter-spacing:.15em}
.hero{display:grid;grid-template-columns:1.3fr .7fr;align-items:center;min-height:250px;padding:20px 0 30px}
.hero h1{font-size:clamp(3rem,7vw,5.7rem);line-height:.96;letter-spacing:-.045em;margin:.5rem 0 1rem}
.hero h1 em{color:#f6bf78}
.sub,.muted{color:#d7c7dd;line-height:1.6}
.ornament{width:210px;height:210px;border:1px solid #b4827e;border-radius:50%;margin:auto;display:grid;place-items:center;position:relative;box-shadow:0 0 70px #66415e66}
.ornament:before{content:'✦';font-size:3rem;color:#f6bf78}
.ornament:after{content:'';position:absolute;inset:18px;border:1px dashed #ad7a7a;border-radius:50%}
.panel{background:#33253f;border:1px solid #594666;border-radius:18px;padding:24px}
.panel-title{font-family:'Playfair Display',Georgia,serif;font-size:1.8rem}
.rule{border-bottom:1px solid #493753;padding:12px 0}
.secret{background:#261b30;border:1px dashed #947182;border-radius:12px;padding:28px 14px;text-align:center;margin:20px 0}
.secret .label{color:#d7c7dd;margin-bottom:10px}
.secret .word{color:#f6bf78;font-family:'Playfair Display',Georgia,serif;font-size:2.4rem;overflow-wrap:anywhere}
div.stButton>button[kind="primary"],.stFormSubmitButton>button{background:#f6bf78!important;color:#291b28!important;border:0!important;font-weight:700!important;min-height:46px;border-radius:9px}
div.stButton>button{border-radius:9px}
[data-testid="stSidebar"]{background:#201728}
@media(max-width:700px){.hero{grid-template-columns:1fr;min-height:0}.ornament{display:none}.panel{padding:17px}}
</style>
""", unsafe_allow_html=True)

def init_state():
    defaults = {
        "view": "Play", "player_count": 4, "player_names": ["", "", "", ""],
        "custom_pairs": [], "word_source": "Built-in Jain pairs", "round": None,
        "previous_pair_key": None
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_state()

def clean(value):
    return " ".join(value.strip().split())

def pair_key(pair):
    return tuple(sorted((pair[0][0].casefold(), pair[1][0].casefold())))

def active_pairs():
    custom = [[(a, "Custom word"), (b, "Custom word")] for a, b in st.session_state.custom_pairs]
    source = st.session_state.word_source
    if source == "Custom pairs only":
        return custom
    if source == "Built-in and custom pairs":
        return WORD_PAIRS + custom
    return WORD_PAIRS

def deal_round(players):
    pool = active_pairs()
    choices = [pair for pair in pool if pair_key(pair) != st.session_state.previous_pair_key] or pool
    selected = random.choice(choices)
    st.session_state.previous_pair_key = pair_key(selected)
    order = random.randrange(2)
    st.session_state.round = {
        "players": players, "shared": selected[order][0],
        "different": selected[1-order][0], "imposter": random.randrange(len(players)),
        "current": 0, "phase": "handoff"
    }

def change_view(view):
    game = st.session_state.round
    if view == "Dictionary" and game and game["phase"] == "word":
        game["phase"] = "handoff"
    st.session_state.view = view

def add_pair(first, second):
    a, b = clean(first), clean(second)
    if not a or not b:
        return "Enter both words."
    if a.casefold() == b.casefold():
        return "The two words must be different."
    candidate = [(a, "Custom"), (b, "Custom")]
    existing = WORD_PAIRS + [[(x, "Custom"), (y, "Custom")] for x, y in st.session_state.custom_pairs]
    if any(pair_key(pair) == pair_key(candidate) for pair in existing):
        return "That pair is already in the word bank."
    st.session_state.custom_pairs.append((a, b))
    return "Pair added."

left_nav, right_nav = st.columns([3, 1])
with left_nav:
    st.markdown("<div style='font-family:Playfair Display,Georgia,serif;font-size:1.35rem;padding-top:8px'><span style='color:#f6bf78'>✦</span> Dharmic Imposter</div>", unsafe_allow_html=True)
with right_nav:
    play_col, dict_col = st.columns(2)
    with play_col:
        if st.button("Play", use_container_width=True, type="primary" if st.session_state.view == "Play" else "secondary"):
            change_view("Play")
            st.rerun()
    with dict_col:
        if st.button("Dictionary", use_container_width=True, type="primary" if st.session_state.view == "Dictionary" else "secondary"):
            change_view("Dictionary")
            st.rerun()
st.divider()

if st.session_state.view == "Play":
    st.markdown("""
    <section class="hero"><div><div class="eyebrow">✦ &nbsp; A JAIN WORD GAME</div>
    <h1>Dharmic<br><em>Imposter.</em></h1>
    <p class="sub">One player gets a different Jain word. Give clues, listen closely, and see who blends in.</p></div>
    <div class="ornament" aria-hidden="true"></div></section>
    """, unsafe_allow_html=True)

    game = st.session_state.round
    if game is None:
        left, right = st.columns([1.8, 1], gap="large")
        with left:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown('<div class="panel-title">Set up your round</div><p class="muted">Enter a name for each player, then pass the phone.</p>', unsafe_allow_html=True)
            count_cols = st.columns([1, 1, 1])
            with count_cols[0]:
                if st.button("−", disabled=st.session_state.player_count <= 3, use_container_width=True):
                    st.session_state.player_count -= 1
                    st.session_state.player_names = st.session_state.player_names[:st.session_state.player_count]
                    st.rerun()
            with count_cols[1]:
                st.markdown(f"<div style='text-align:center;padding-top:8px;font-weight:700'>{st.session_state.player_count} players</div>", unsafe_allow_html=True)
            with count_cols[2]:
                if st.button("+", disabled=st.session_state.player_count >= 24, use_container_width=True):
                    st.session_state.player_count += 1
                    st.session_state.player_names.append("")
                    st.rerun()
            names = []
            name_cols = st.columns(2)
            for i in range(st.session_state.player_count):
                with name_cols[i % 2]:
                    old = st.session_state.player_names[i] if i < len(st.session_state.player_names) else ""
                    names.append(st.text_input(f"Player {i+1}", value=old, key=f"player_name_{i}", placeholder="Name", max_chars=40))
            st.session_state.player_names = names
            st.markdown("**Word source**")
            options = ["Built-in Jain pairs", "Custom pairs only", "Built-in and custom pairs"]
            selected_source = st.session_state.word_source
            st.session_state.word_source = st.selectbox("Word source", options, index=options.index(selected_source), label_visibility="collapsed")
            with st.expander("Manage custom pairs"):
                st.caption("Add two distinct words that could share a clue. Custom pairs last for this active session.")
                a_col, b_col = st.columns(2)
                first = a_col.text_input("First word", key="custom_first", max_chars=60)
                second = b_col.text_input("Second word", key="custom_second", max_chars=60)
                if st.button("Add pair", key="add_custom"):
                    result = add_pair(first, second)
                    if result == "Pair added.":
                        st.session_state.custom_first = ""
                        st.session_state.custom_second = ""
                        st.success(result)
                    else:
                        st.error(result)
                for idx, (a, b) in enumerate(st.session_state.custom_pairs):
                    row_a, row_b = st.columns([4, 1])
                    row_a.write(f"{a} / {b}")
                    if row_b.button("Remove", key=f"remove_pair_{idx}"):
                        st.session_state.custom_pairs.pop(idx)
                        st.rerun()
            if st.button("Deal secret words ✦", type="primary", use_container_width=True):
                cleaned = [clean(name) for name in names]
                missing = next((i for i, name in enumerate(cleaned) if not name), None)
                if missing is not None:
                    st.error(f"Enter a name for Player {missing+1}.")
                elif not active_pairs():
                    st.error("No word pairs available. Add a custom pair or select built-in pairs.")
                else:
                    deal_round(cleaned)
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with right:
            st.markdown('<div class="panel"><div class="panel-title">How to play</div>', unsafe_allow_html=True)
            rules = [
                ("Peek in private", "Reveal your word, memorize it, then hide it before passing the phone."),
                ("Trade clues aloud", "Take turns giving one clue about your word. Keep the word itself secret."),
                ("Vote together", "Vote for the player you think got a different word, then reveal the result.")
            ]
            for title, description in rules:
                st.markdown(f'<div class="rule"><b>{title}</b><div class="muted" style="margin-top:4px">{description}</div></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        players, current, phase = game["players"], game["current"], game["phase"]
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        if phase in ("handoff", "word"):
            st.markdown(f'<div class="eyebrow">PLAYER {current+1} OF {len(players)}</div>', unsafe_allow_html=True)
            if phase == "handoff":
                st.markdown(f'<div class="panel-title">Pass the phone to {players[current]}</div><p class="muted">Look away while the next player takes their turn.</p>', unsafe_allow_html=True)
                if st.button("Reveal my word", type="primary", use_container_width=True):
                    game["phase"] = "word"
                    st.rerun()
            else:
                st.markdown(f'<div class="panel-title">{players[current]}, your word is ready</div><p class="muted">Memorize it before passing the phone.</p>', unsafe_allow_html=True)
                word = game["different"] if current == game["imposter"] else game["shared"]
                st.markdown(f'<div class="secret"><div class="label">Your secret word</div><div class="word">{word}</div></div>', unsafe_allow_html=True)
                if st.button("Hide my word & continue", type="primary", use_container_width=True):
                    game["current"] += 1
                    game["phase"] = "offline" if game["current"] == len(players) else "handoff"
                    st.rerun()
        elif phase == "offline":
            st.markdown('<div class="eyebrow">ALL WORDS DEALT</div><div class="panel-title">Time to play offline</div><p class="muted">Take turns giving clues, discuss, and vote as a group. When everyone has voted, reveal the result.</p>', unsafe_allow_html=True)
            if st.button("We voted · Reveal the result", type="primary", use_container_width=True):
                game["phase"] = "results"
                st.rerun()
        else:
            imposter = game["imposter"]
            st.markdown(f'<div class="eyebrow">ROUND RESULT</div><div class="panel-title">{players[imposter]} was the Imposter</div><p class="muted">Compare the two words and start another round with the same group.</p>', unsafe_allow_html=True)
            word_cols = st.columns(2)
            with word_cols[0]:
                st.markdown(f'<div class="secret"><div class="label">Group word</div><div class="word">{game["shared"]}</div></div>', unsafe_allow_html=True)
            with word_cols[1]:
                st.markdown(f'<div class="secret"><div class="label">Imposter word</div><div class="word">{game["different"]}</div></div>', unsafe_allow_html=True)
            if st.button("Play another round", type="primary", use_container_width=True):
                deal_round(players)
                st.rerun()
            if st.button("Edit players", use_container_width=True):
                st.session_state.round = None
                st.session_state.player_count = len(players)
                st.session_state.player_names = players[:]
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown('<div style="padding:30px 0 20px"><div class="eyebrow">✦ &nbsp; THE WORD BANK</div><h1 style="font-size:clamp(3rem,7vw,5rem);margin:.5rem 0">Jain <em style="color:#f6bf78">dictionary.</em></h1><p class="muted">Browse the Jain ideas, practices and people that can appear in a round.</p></div>', unsafe_allow_html=True)
    with st.expander("See all built-in word pairs"):
        for pair in WORD_PAIRS:
            st.write(f"• {pair[0][0]} / {pair[1][0]}")
    query = st.text_input("Search the dictionary", placeholder="Try Ahimsa or forgiveness")
    entries = sorted([entry for pair in WORD_PAIRS for entry in pair], key=lambda item: item[0].casefold())
    matches = [entry for entry in entries if query.casefold() in f"{entry[0]} {entry[1]}".casefold()]
    st.caption(f"{len(matches)} {'term' if len(matches) == 1 else 'terms'}" if matches else "No matching terms")
    columns = st.columns(3)
    for index, (word, meaning) in enumerate(matches):
        with columns[index % 3]:
            st.markdown(f'<div class="panel" style="padding:16px;margin-bottom:12px"><div style="font-family:Playfair Display,Georgia,serif;color:#f6bf78;font-size:1.35rem">{word}</div><div class="muted" style="margin-top:6px;line-height:1.5">{meaning}</div></div>', unsafe_allow_html=True)
    st.markdown("References: [JAINA Education Committee](https://jcgb.org/wp-content/uploads/2025/09/jes203_first_step_of_jainism_000125_data.pdf#page=141), [JAINA festival resources](https://www.jaina.org/page/paryushanparv1?terms=paryushan), and [Melbourne Shwetambar Jain Sangh glossary](https://www.msjs.org.au/resources/glossary/).")

st.markdown("<div style='border-top:1px solid #47364f;margin-top:30px;padding-top:16px;color:#c5b2ce;font-size:.875rem'>✦ &nbsp; A pass-the-phone party game</div>", unsafe_allow_html=True)
