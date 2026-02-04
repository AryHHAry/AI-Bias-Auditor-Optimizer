import random
from pulp import LpMaximize, LpProblem, LpStatus, lpSum, LpVariable

def get_humane_recommendations(text, bias_scores):
    """
    Generates text recommendations based on detected biases.
    """
    recommendations = []
    
    if bias_scores.get('gender', 0) > 0.3:
        recommendations.append("High Gender Bias detected. Consider using gender-neutral terms (e.g., 'firefighter' instead of 'fireman').")
    
    if bias_scores.get('race', 0) > 0.3:
        recommendations.append("Potential Racial Bias detected. Ensure diverse representation in your descriptions.")
        
    if bias_scores.get('social', 0) > 0.3:
        recommendations.append("Social Class markers found. Avoid stereotypes related to economic status.")
        
    if not recommendations:
        recommendations.append("Content looks relatively balanced! Consider verifying cultural nuances manually.")
        
    return recommendations

def clean_content_suggestion(text):
    """
    Mock function to suggest a 'cleaned' version of the text.
    In a real app, this would use an LLM.
    """
    # Simple mock replacements
    replacements = {
        "man": "person", 
        "woman": "person",
        "businessman": "business professional", 
        "housewife": "homemaker",
        "mankind": "humanity"
    }
    
    cleaned_text = text
    for old, new in replacements.items():
        cleaned_text = cleaned_text.replace(old, new)
        
    return cleaned_text

def optimize_fix_plan(bias_scores, constraints):
    """
    Uses PuLP to calculate the 'Optimal Mix' of interventions.
    This is a conceptual optimization to show the feature capabilities.
    
    We want to Maximize 'Ethical Score' subject to 'Effort' constraints.
    """
    
    # Variables: 0 to 1 representing intensity of applying a fix
    x_gender = LpVariable(name="Fix_Gender", lowBound=0, upBound=1)
    x_race = LpVariable(name="Fix_Race", lowBound=0, upBound=1)
    x_social = LpVariable(name="Fix_Social", lowBound=0, upBound=1)
    
    # Problem
    model = LpProblem(name="Ethical_Optimization", sense=LpMaximize)
    
    # Objective: Maximize reduction in bias (weighted by current score)
    model += (x_gender * bias_scores.get('gender', 0) + 
              x_race * bias_scores.get('race', 0) + 
              x_social * bias_scores.get('social', 0)), "Total_Bias_Reduction"
              
    # Constraint: Total effort (sum of intensities) <= max_effort (e.g. 1.5 units)
    # This simulates that you can't rewrite EVERYTHING at once without losing meaning.
    model += (x_gender + x_race + x_social <= 1.5), "Max_Effort_Constraint"
    
    status = model.solve()
    
    return {
        "status": LpStatus[model.status],
        "gender_fix_intensity": x_gender.value(),
        "race_fix_intensity": x_race.value(),
        "social_fix_intensity": x_social.value()
    }
