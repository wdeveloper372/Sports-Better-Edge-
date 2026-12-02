import sys
from pathlib import Path
from starlette import background
import streamlit as st


sys.path.append(str(Path(__file__).resolve().parent.parent))

#st.image("assests/sbe_logo.svg", width=320)

# st.login()
# st.logout()
# st.user()

#password to gain access
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    password = st.text_input("Password", type="password", key="login_pw")
    if password:
        if password == st.secrets["app_password"]:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid password")
    st.stop()
#password to gain access
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    password = st.text_input("Password", type="password", key="login_pw")
    if password:
        if password == st.secrets["app_password"]:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid password")
    st.stop()

#password to gain access
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    password = st.text_input("Password", type="password", key="login_pw")
    if password:
        if password == st.secrets["app_password"]:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid password")
    st.stop()

from edge_calculator_script.sports_bet import (
    nfl_team_fair_prob,
    soccer_team_fair_prob,
    individual_soccer_player,
    devig_to_probability,
    normalize_probability,
    edge,
)

st.title("Welcome to the Edge Calculator!")

choice = st.selectbox(
    "What are you checking?",
    ["NFL team to win", "Soccer team to win", "Soccer player", "NFL player"],
)

if choice == "NFL team to win":
    team_name = st.text_input("Target team name", key="nfl_team_name")
    team_odds = st.number_input("Target team's odds (e.g. -150)", value=-150.0, step=1.0, key="nfl_team")
    opp_odds = st.number_input("Opponent's odds (e.g. 130)", value=130.0, step=1.0, key="nfl_opp")
    market_price = st.number_input("Market price (e.g. 58)", value=58.0, key="nfl_market")

    if st.button("Calculate", key="nfl_button"):
        true_prob = nfl_team_fair_prob(team_odds, opp_odds)
        market_prob = normalize_probability(market_price)
        edge_percent, recommend = edge(true_prob, market_prob)
        st.write(f"Target team: {team_name}")
        st.write(f"True probability: {true_prob:.2%}")
        st.write(f"Market probability: {market_prob:.2%}")
        st.write(f"Edge: {edge_percent:+.2f}%")
        if edge_percent < 0:
            st.markdown(f"**Recommend:** <span style='background:#c0392b;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        elif edge_percent < 2.0:
            st.markdown(f"**Recommend:** <span style='background:#d35400;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Recommend:** <span style='background:#1e8449;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        

elif choice == "Soccer team to win":
    team_name = st.text_input("Target team name", key="soc_team_name")
    team_odds = st.number_input("Target team's odds (e.g. -250)", value=-250.0, step=1.0, key="soc_team")
    opp_odds = st.number_input("Other team's odds (e.g. 650)", value=650.0, step=1.0, key="soc_opp")
    draw_odds = st.number_input("Draw odds (e.g. 380)", value=380.0, step=1.0, key="soc_draw")
    market_price = st.number_input("Market price (e.g. 65)", value=65.0, key="soc_market")

    if st.button("Calculate", key="soc_button"):
        true_prob = soccer_team_fair_prob(team_odds, opp_odds, draw_odds)
        market_prob = normalize_probability(market_price)
        edge_percent, recommend = edge(true_prob, market_prob)
        st.write(f"Target team: {team_name}")
        st.write(f"True probability: {true_prob:.2%}")
        st.write(f"Market probability: {market_prob:.2%}")
        st.write(f"Edge: {edge_percent:+.2f}%")
        if edge_percent < 0:
            st.markdown(f"**Recommend:** <span style='background:#c0392b;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        elif edge_percent < 2.0:
            st.markdown(f"**Recommend:** <span style='background:#d35400;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Recommend:** <span style='background:#1e8449;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)

elif choice == "Soccer player":
    player_name = st.text_input("Player name", key="plr_name")
    player_odds = st.number_input("Player 'Yes' odds (e.g. 105)", value=105.0, step=1.0, key="plr_odds")
    side = st.selectbox("Which side?", ["yes", "no"], key="plr_side")
    vig = st.number_input("Vig (default 0.05)", value=0.05, key="plr_vig")
    market_price = st.number_input("Market price (e.g. 41)", value=41.0, key="plr_market")

    if st.button("Calculate", key="plr_button"):
        true_prob = individual_soccer_player(player_odds, vig=vig, side=side)
        market_prob = normalize_probability(market_price)
        edge_percent, recommend = edge(true_prob, market_prob)
        st.write(f"Player: {player_name}") 
        st.write(f"True probability: {true_prob:.2%}")
        st.write(f"Market probability: {market_prob:.2%}")
        st.write(f"Edge: {edge_percent:+.2f}%")
        if edge_percent < 0:
            st.markdown(f"**Recommend:** <span style='background:#c0392b;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        elif edge_percent < 2.0:
            st.markdown(f"**Recommend:** <span style='background:#d35400;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Recommend:** <span style='background:#1e8449;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend}</span>", unsafe_allow_html=True)

elif choice == "NFL player":
    player_name = st.text_input("Player name", key="nflp_name")
    odds_a = st.number_input("Pinnacle odds, Over (e.g. -118)", value=-118.0, step=1.0, key="nflp_oa")
    odds_b = st.number_input("Pinnacle odds, Under  (e.g. -112)", value=-112.0, step=1.0, key="nflp_ob")
    price_a = st.number_input("Polymarket price, Yes (e.g. 55)", value=55.0, key="nflp_pa")
    price_b = st.number_input("Polymarket price, No (e.g. 46)", value=46.0, key="nflp_pb")

    if st.button("Calculate", key="nflp_button"):
        true_a, true_b = devig_to_probability(odds_a, odds_b)
        edge_a, recommend_a = edge(true_a, normalize_probability(price_a))
        edge_b, recommend_b = edge(true_b, normalize_probability(price_b))
        st.write(f"Player: {player_name}")
        st.write(f"Bet yes:  Over edge: {edge_a:+.2f}% - {recommend_a}")
        st.write(f"Bet no:  Under edge: {edge_b:+.2f}% - {recommend_b}")
        if edge_a < 0:
            st.markdown(f"**Recommend:** <span style='background:#c0392b;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_a}</span>", unsafe_allow_html=True)
        elif edge_a < 2.0:
            st.markdown(f"**Recommend:** <span style='background:#d35400;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_a}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Recommend:** <span style='background:#1e8449;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_a}</span>", unsafe_allow_html=True)
        if edge_b < 0:
            st.markdown(f"**Recommend:** <span style='background:#c0392b;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_b}</span>", unsafe_allow_html=True)
        elif edge_b < 2.0:
            st.markdown(f"**Recommend:** <span style='background:#d35400;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_b}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Recommend:** <span style='background:#1e8449;color:white;padding:2px 8px;border-radius:4px;font-weight:bold'>{recommend_b}</span>", unsafe_allow_html=True)

st.text("\n**REMEMBER NEED A POSITIVE EDGE ABOVE 2 %. POSITIVE EDGE TELLS YOU" 
                "\nWHEN TO BET AND TRUE PROBABILITY TELL" 
                "\nHOW MUCH YOU SHOULD BET**")


