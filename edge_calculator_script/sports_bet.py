from datetime import datetime
from pathlib import Path
from fpdf import FPDF


def convert_american_odds_to_probability(odds: float) -> float:
    """Convert positive or negative American odds into raw implied probability."""
    if odds == 0:
        raise ValueError("American odds cannot be 0.")

    if odds < 0:
        positive_magnitude = abs(odds)
        raw_probability = positive_magnitude / (positive_magnitude + 100.0)
    else:
        raw_probability = 100.0 / (odds + 100.0)

    return round(raw_probability, 4)


def devig_to_probability(team_a_odds: float, team_b_odds: float) -> tuple[float, float]:
    """Remove vig from two-way sharp odds and return normalized true probabilities."""
    implied_a = convert_american_odds_to_probability(team_a_odds)
    implied_b = convert_american_odds_to_probability(team_b_odds)
    total_implied = implied_a + implied_b

    true_prob_a = implied_a / total_implied
    true_prob_b = implied_b / total_implied
    return true_prob_a, true_prob_b


def normalize_probability(value: float) -> float:
    """Convert a probability input like 55 (percent) or 0.55 (decimal) into 0.55."""
    return value / 100.0 if value > 1 else value


def nfl_team_fair_prob(team_odds: float, opponent_odds: float) -> float:
    """Calculate a single NFL team's fair win probability using two-way devig."""
    team_prob = convert_american_odds_to_probability(team_odds)
    opponent_prob = convert_american_odds_to_probability(opponent_odds)
    return team_prob / (team_prob + opponent_prob)


def soccer_team_fair_prob(team_odds: float, opponent_odds: float, teams_to_draw: float) -> float:
    """Calculate a single soccer team's fair win probability using three-way devig."""
    team_prob = convert_american_odds_to_probability(team_odds)
    opponent_prob = convert_american_odds_to_probability(opponent_odds)
    draw_prob = convert_american_odds_to_probability(teams_to_draw)
    return team_prob / (team_prob + opponent_prob + draw_prob)


def individual_soccer_player(player_odds: float, vig: float = 0.05, side: str = "yes") -> float:
    """Calculate the fair probability for an individual soccer player prop."""
    yes_prob = convert_american_odds_to_probability(player_odds) / (1.0 + vig)
    if side.strip().lower() == "yes":
        return yes_prob
    if side.strip().lower() == "no":
        return 1.0 - yes_prob
    raise ValueError("Side must be 'yes' or 'no'.")


def edge(true_prob: float, market_prob: float) -> tuple[float, str]:
    """Calculate edge in percentage points and return a recommendation."""
    edge_percent = (true_prob - market_prob) * 100

    if edge_percent < 0:
        recommend = "PASS DONT BET ON THIS!!"
    elif edge_percent < 2.0:
        recommend = "Consider Betting the odds are not that great"
    else:
        recommend = "Go for it! The odds are in your favor!"

    return edge_percent, recommend


def save_results_to_pdf(entries: list[str], filename: str | None = None) -> Path:
    """Save calculated edge results into the project's 'pdf' folder."""
    pdf_folder = Path(__file__).resolve().parent.parent / "pdf"
    pdf_folder.mkdir(exist_ok=True)

    if filename is None:
        timestamp = datetime.now().strftime("%m%d%Y_%H%M%S")
        filename = f"edge_results_{timestamp}.pdf"

    output_path = pdf_folder / filename

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Time New Roman", style="B", size=12)
    pdf.cell(0, 10, text="Sports Betting Edge Calculator Results", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Time New Roman", size=12)
    pdf.cell(
        0,
        8,
        text=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(4)

    pdf.set_font("Time New Roman", size=12)
    for entry in entries:
        pdf.multi_cell(0, 7, text=entry)
        pdf.ln(3)

    pdf.output(str(output_path))
    return output_path

    


"""def main() -> None:
    
    This was the original script but since we are using streamlit and just importing
    the functions we no longer are using this portion. We dont remove it since it may come handy in the
    future.


    results_log: list[str] = []

    while True:
        print("\nWelcome to the Edge Calculator!")
        print("Choose an option: 1, 2, 3, or 4")

        selection = input(
            "What are you checking: NFL team to win: 1, Soccer team to win: 2, "
            "Individual soccer player: 3 or Individual NFL player: 4? "
        ).strip().lower()

        if selection == "1":
            nfl_team_name = input("Enter NFL team name: ").strip()
            team_odds = float(input("Enter target NFL team's odds (e.g. -150): "))
            opp_odds = float(input("Enter opponent NFL team's odds (e.g. +130): "))
            market_price = float(input("Enter market price for target team (e.g. 58 or 0.58): "))

            true_prob = nfl_team_fair_prob(team_odds, opp_odds)
            market_prob = normalize_probability(market_price)
            edge_percent, recommend = edge(true_prob, market_prob)

            summary = (
                f"NFL Team ({nfl_team_name}) -> True Prob: {true_prob:.2%} | "
                f"Market Prob: {market_prob:.2%} | Edge: {edge_percent:+.2f}% | {recommend}"
            )
            print("\n" + summary)
            results_log.append(summary)

        elif selection == "2":
            soccer_team_name = input("Enter soccer team name: ").strip()
            team_odds = float(input("Enter target soccer team's odds (e.g. -250): "))
            opp_odds = float(input("Enter other soccer team's odds (e.g. +650): "))
            draw_odds = float(input("Enter draw odds (e.g. +380): "))
            market_price = float(input("Enter market price for target team (e.g. 65 or 0.65): "))

            true_prob = soccer_team_fair_prob(team_odds, opp_odds, draw_odds)
            market_prob = normalize_probability(market_price)
            edge_percent, recommend = edge(true_prob, market_prob)

            summary = (
                f"Soccer Team ({soccer_team_name}) -> True Prob: {true_prob:.2%} | "
                f"Market Prob: {market_prob:.2%} | Edge: {edge_percent:+.2f}% | {recommend}"
            )
            print("\n" + summary)
            results_log.append(summary)

        elif selection == "3":
            soccer_player_name = input("Enter soccer player name: ").strip()
            player_odds = float(input("Enter soccer player 'Yes' odds (e.g. +105 or +200): "))
            side = input("Which side are you checking ('yes' or 'no')? ").strip().lower()
            vig_input = input("Enter assumed vig decimal (press Enter for default 0.05): ").strip()
            vig = float(vig_input) if vig_input else 0.05
            market_price = float(input("Enter market price for this side (e.g. 41 or 0.41): "))

            true_prob = individual_soccer_player(player_odds, vig=vig, side=side)
            market_prob = normalize_probability(market_price)
            edge_percent, recommend = edge(true_prob, market_prob)

            summary = (
                f"Soccer Player - {soccer_player_name} ({side.upper()}) -> "
                f"True Prob: {true_prob:.2%} | Market Prob: {market_prob:.2%} | "
                f"Edge: {edge_percent:+.2f}% | {recommend}"
            )
            print("\n" + summary)
            results_log.append(summary)

        elif selection == "4":
            nfl_player_name = input("Enter NFL player name: ").strip()
            pinnacle_side_a = float(input("Enter Pinnacle's odds for Side A (e.g. -118): "))
            pinnacle_side_b = float(input("Enter Pinnacle's odds for Side B (e.g. -112): "))
            polymarket_price_a = float(input("Enter Polymarket price for Side A (e.g. 55 or 0.55): "))
            polymarket_price_b = float(input("Enter Polymarket price for Side B (e.g. 46 or 0.46): "))

            true_prob_a, true_prob_b = devig_to_probability(pinnacle_side_a, pinnacle_side_b)

            market_prob_a = normalize_probability(polymarket_price_a)
            market_prob_b = normalize_probability(polymarket_price_b)

            edge_percent_a, recommend_a = edge(true_prob_a, market_prob_a)
            edge_percent_b, recommend_b = edge(true_prob_b, market_prob_b)

            summary = (
                f"NFL Player - {nfl_player_name}\n"
                f"  Side A -> True Prob: {true_prob_a:.2%} | Market Prob: {market_prob_a:.2%} | "
                f"Edge: {edge_percent_a:+.2f}% | {recommend_a}\n"
                f"  Side B -> True Prob: {true_prob_b:.2%} | Market Prob: {market_prob_b:.2%} | "
                f"Edge: {edge_percent_b:+.2f}% | {recommend_b}"
            )
            print("\n" + summary)
            results_log.append(summary)

        else:
            print("Invalid selection. Please choose from the available options 1, 2, 3, or 4.")

        another_calculation = input("\nDo you want to calculate another edge? (yes/no): ").strip().lower()
        if another_calculation != "yes":
            if results_log:
                saved_file = save_results_to_pdf(results_log)
                print(f"Results saved to PDF: {saved_file}")
            else:
                print("No valid calculations to save.")
            print("Thank you for using the edge calculator!")
            break
    

if __name__ == "__main__":
    main()
      """