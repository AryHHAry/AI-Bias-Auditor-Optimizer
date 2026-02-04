import matplotlib.pyplot as plt
import networkx as nx
import streamlit as st
import io

def plot_bias_breakdown(scores):
    """
    Creates a bar chart of bias scores.
    """
    # Filter out non-category keys
    categories = ['gender', 'race', 'social']
    values = [scores.get(c, 0) for c in categories]
    
    fig, ax = plt.subplots(figsize=(6, 4))
    colors = ['#FF4B4B', '#1C83E1', '#FFA425']
    
    bars = ax.bar(categories, values, color=colors)
    
    # Add labels
    ax.set_ylim(0, 1.0)
    ax.set_ylabel('Bias Probability')
    ax.set_title('Bias Score Breakdown')
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height*100:.1f}%',
                ha='center', va='bottom')
                
    return fig

def plot_entanglement_graph(edges):
    """
    Creates a network graph showing entangled biases.
    """
    G = nx.Graph()
    
    # Add nodes
    G.add_node("Gender", color='#FF4B4B')
    G.add_node("Race", color='#1C83E1')
    G.add_node("Social", color='#FFA425')
    
    # Add edges
    for u, v, weight in edges:
        G.add_edge(u, v, weight=weight)
        
    pos = nx.spring_layout(G, seed=42)
    
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=2000, node_color=['#FF4B4B', '#1C83E1', '#FFA425'], alpha=0.9)
    
    # Draw edges
    weights = [G[u][v]['weight'] * 5 for u, v in G.edges()]
    nx.draw_networkx_edges(G, pos, width=weights, edge_color='gray')
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif', font_color='white')
    
    ax.set_title("Quantum-Inspired Entanglement Graph")
    ax.axis('off')
    
    return fig
