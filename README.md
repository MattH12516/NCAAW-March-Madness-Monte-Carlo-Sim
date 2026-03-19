# March Madness Monte Carlo Simulator

A probabilistic NCAA Tournament simulator that Warrne Nolan's ratings with Monte Carlo Simulation to predict future tournament outcomes.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Overview

This project simulates the NCAA March Madness tournament by running 10,000+ random tournament paths using win probabilities derived from advanced basketball metrics. 

**Example Results of the 1 Seeds in 2026:**
- Connecticut: 45.8% championship probability 
- Texas: 18.1% 
- South Carolina: 15.5%
- UCLA: 12.6%


## Features

- **Monte Carlo Simulation**: Runs 10,000+ tournament simulations to calculate advance probabilities
- **Model Approach**: Uses Warren Nolan's ratings for robust predictions
- **Interactive HTML Output**: Searchable, sortable results table with probability highlighting
- **Clean Modular Code**: Separated concerns for maintainability and testing

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/NCAWW-March-Madness-Monte-Carlo-Simulation.git
cd March-Madness-Monte-Carlo-Simulation

# Install dependencies
pip install -r requirements.txt
```

### Running the Simulation

```bash
# From the project root directory
cd src
python ncaaw_test_monte_carlo_.py
```
This will:
1. Load tournament data from CSV files
2. Run 10,000 Monte Carlo simulations
3. Generate `monte_carlo_results.html` with interactive results

### Viewing Results

Open `outputs/monte_carlo_results.html` from your folder then it should open in your browser to see:
- All 68 teams' advance probabilities for each round
- Searchable/sortable interactive table
- Color-coded by seed with probability highlighting
- Methodology explanation

**See example output** -- Example from actual simulation run

![Monte Carlo Results Example](html_Monte_Carlo_Results_Example.png)

## Methodology

### 1. Data Source
- **Warren Nolan**: offensive and defensive ratings and pace=

### 2. Score Prediction
For each matchup, predicted scores are calculated using:
```
Score = (Team AdjO × Opponent AdjD × Tempo) / (D1_avg_def × 100)
```

The model also adds on an arbitrary weight that effects these ratings based on how strong the teams SOS is.

### 3. Win Probability Conversion
Point spreads are converted to win probabilities using empirical lookup tables based on historical NCAA tournament data.

### 4. Monte Carlo Simulation
```python
for simulation in range(10000):
    bracket = simulate_tournament()
    # For each game:
    #   - Calculate win probability
    #   - Random outcome: if random() < win_prob, team1 wins
    #   - Advance winner to next round
    record_results(bracket)

# Convert counts to probabilities
for team in all_teams:
    team.championship_prob = times_won_championship / 10000
```

### 5. Why Monte Carlo?
- **Captures path dependency**: Early upsets change everyone's bracket position
- **Models variance**: Shows distribution of outcomes, not just point estimates
- **Industry standard**: Used by professional sports analytics
- **Interpretable**: "Ran 10,000 tournaments" is easier to explain than complex probability trees

### Key Technologies
- **Python 3.8+**: Core simulation logic
- **Pandas**: Data manipulation and analysis
- **HTML/CSS/JavaScript**: Interactive results visualization

### Performance
- Simulates 10,000 complete tournaments in ~30-60 seconds
- Processes 64 games per tournament × 10,000 = 640,000 game simulations
- Efficient probability lookup using pre-computed spread-to-win tables


**Full advance probabilities** available in the HTML output for all teams and all rounds.

## Note on Play-In Games

This simulation does not handle play-in games for simplification. For most accurate results, update the bracket in `src/simulate_monte_carlo.py` after play-in games are completed.

## Requirements

```
pandas>=1.3.0
```
## Contributing

This is a personal portfolio project, but suggestions and feedback are welcome! Feel free to open an issue if you find bugs or have ideas for improvements.

## License

MIT License - feel free to use this code for your own projects.

## Acknowledgments

- **Warrem Nolan** (warrennolan.com) - has NCAAW analytics


**Note**: This simulator is for educational and analytical purposes.