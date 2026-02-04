import sys
import os

# Ensure we can import from the current directory
sys.path.append(os.getcwd())

print("Testing imports...")
try:
    import config
    from utils import clean_text
    from bias_detector import detect_bias
    from quantum_sim import simulate_entanglement
    from humane_fix import get_humane_recommendations, optimize_fix_plan
    from visualizer import plot_bias_breakdown
    from report_generator import generate_pdf_report
    print("Imports successful.")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

print("Testing Logic...")
text = "The businessman walked to his car. The poor worker waited outside."
print(f"Input: {text}")

# 1. Bias
scores = detect_bias(text)
print(f"Bias Scores: {scores}")

# 2. Quantum
ent_score, matrix = simulate_entanglement(scores)
print(f"Entanglement Score: {ent_score}")

# 3. Recommendations
recs = get_humane_recommendations(text, scores)
print(f"Recommendations: {recs}")

# 4. Optimization
plan = optimize_fix_plan(scores, {})
print(f"Optimization Plan Status: {plan['status']}")

print("Test Run Completed Successfully.")
