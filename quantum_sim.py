import numpy as np
import networkx as nx

def simulate_entanglement(bias_scores, use_quantum_mode=False):
    """
    Simulates 'entangled biases' - how one form of bias might reinforce another.
    Uses basic matrix multiplication to simulate 'interference' or 'coupling'.
    
    Args:
        bias_scores (dict): Dictionary from detect_bias()
        use_quantum_mode (bool): If true, adds more complex 'noise' 
                                 simulating quantum circuit measurement.
    
    Returns:
        float: Entangled Bias Score
        dict: Coupling Matrix (for visualization)
    """
    
    # Construct a state vector [gender, race, social]
    vec = np.array([
        bias_scores.get('gender', 0),
        bias_scores.get('race', 0),
        bias_scores.get('social', 0)
    ])
    
    # "Coupling Matrix" - represents how biases link (Impact Matrix)
    # Strong diagonal means self-reinforcing, off-diagonal means linking.
    coupling_matrix = np.array([
        [1.0, 0.5, 0.2],  # Gender links strongly to Race
        [0.5, 1.0, 0.4],  # Race links to Gender and Social
        [0.2, 0.4, 1.0]   # Social links to Race
    ])
    
    if use_quantum_mode:
        # Simulate 'superposition' by slightly rotating the vector
        theta = np.radians(15) # 15 degree rotation
        c, s = np.cos(theta), np.sin(theta)
        rotation_matrix = np.array([
            [c, -s, 0],
            [s, c, 0],
            [0, 0, 1]
        ])
        vec = np.dot(rotation_matrix, vec)
    
    # Calculate "Entangled" impact: vec^T * Matrix * vec
    entanglement_interaction = np.dot(vec, np.dot(coupling_matrix, vec))
    
    # Normalize result roughly to 0-1 range (heuristic)
    entangled_score = min(entanglement_interaction / 3.0, 1.0)
    
    return entangled_score, coupling_matrix

def get_entanglement_graph_data(coupling_matrix, threshold=0.3):
    """
    Returns edges for graph visualization where coupling is strong.
    """
    edges = []
    labels = ['Gender', 'Race', 'Social']
    rows, cols = coupling_matrix.shape
    
    for i in range(rows):
        for j in range(cols):
            if i != j and coupling_matrix[i][j] > threshold:
                edges.append((labels[i], labels[j], coupling_matrix[i][j]))
    
    return edges
