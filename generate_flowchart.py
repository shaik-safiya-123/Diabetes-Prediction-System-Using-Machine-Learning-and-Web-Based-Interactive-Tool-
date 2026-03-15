
import matplotlib.pyplot as plt
import networkx as nx

def create_flowchart():
    # Define the nodes and their positions for a vertical flow
    pos = {
        'Start': (0, 10),
        'User Input': (0, 8),
        'Data Preprocessing': (0, 6),
        'Model Prediction': (0, 4),
        'Diabetes?': (0, 2),
        'Positive': (-2, 0),
        'Negative': (2, 0),
        'Display Result': (0, -2),
        'End': (0, -4)
    }

    # Create a directed graph
    G = nx.DiGraph()
    
    # Add nodes
    for node in pos:
        G.add_node(node)

    # Add edges
    edges = [
        ('Start', 'User Input'),
        ('User Input', 'Data Preprocessing'),
        ('Data Preprocessing', 'Model Prediction'),
        ('Model Prediction', 'Diabetes?'),
        ('Diabetes?', 'Positive'),
        ('Diabetes?', 'Negative'),
        ('Positive', 'Display Result'),
        ('Negative', 'Display Result'),
        ('Display Result', 'End')
    ]
    G.add_edges_from(edges)

    plt.figure(figsize=(8, 10))
    
    # Draw nodes
    # Different colors for different types of nodes
    node_colors = []
    for node in G.nodes():
        if node in ['Start', 'End']:
            node_colors.append('#90EE90')  # Light green
        elif node == 'Diabetes?':
            node_colors.append('#FFD700')  # Gold for decision
        elif node in ['Positive', 'Negative']:
            node_colors.append('#FFA07A')  # Light salmon
        else:
            node_colors.append('#ADD8E6')  # Light blue

    # Draw the graph
    nx.draw(G, pos, with_labels=True, 
            node_color=node_colors, 
            node_size=3000, 
            font_size=10, 
            font_weight='bold', 
            arrows=True, 
            edge_color='gray',
            arrowsize=20,
            node_shape='s',  # Box shape
            bbox=dict(facecolor="white", edgecolor="black", boxstyle="round,pad=0.2")
           )

    # Add labels to decision edges specifically?
    # Harder with standard nx.draw, but structure is clear enough.
    
    plt.title("Diabetes Prediction Application Flow", fontsize=15)
    plt.axis('off')
    plt.tight_layout()
    
    output_file = 'flowchart.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Flowchart saved as {output_file}")

if __name__ == "__main__":
    try:
        import matplotlib
        import networkx
        create_flowchart()
    except ImportError as e:
        print(f"Missing libraries: {e}")
        print("Please install: pip install matplotlib networkx")
