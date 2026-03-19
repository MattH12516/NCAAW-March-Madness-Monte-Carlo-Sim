"""
Test runner for Women's March Madness Monte Carlo simulation
"""
import pandas as pd
from ncaaw_simulate_monte_carlo import run_monte_carlo_simulation
from generate_html import save_html

# Load data
print("Loading tournament data...")
warren_data = pd.read_csv('warren_nolan_tournament_data.csv')
sos_data = pd.read_csv('sos_rankings.csv')

print(f"Loaded {len(warren_data)} teams from Warren Nolan")
print(f"Loaded {len(sos_data)} teams with SOS rankings")
print()

# Run Monte Carlo simulation
probabilities = run_monte_carlo_simulation(warren_data, sos_data, n_sims=10000)

# Generate HTML output
save_html(probabilities, filename='monte_carlo_results.html', n_sims=10000)

print("\n" + "="*70)
print("✓ All outputs generated successfully!")
print("="*70)
print("  → Terminal: Full results printed above")
print("  → HTML: monte_carlo_results.html (open in browser)")
print("="*70)