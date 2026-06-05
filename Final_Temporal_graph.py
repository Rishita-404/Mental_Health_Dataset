import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("mental_health_multimodal.csv")

# Sort data
df = df.sort_values(["Student_ID", "Day"])

# Create directed graph
G = nx.DiGraph()

# Feature columns
feature_cols = [
    col for col in df.columns
    if col not in ["Student_ID", "Day"]
]

# Create nodes
for idx, row in df.iterrows():

    node_id = idx

    features = row[feature_cols].to_dict()

    G.add_node(
        node_id,
        student=row["Student_ID"],
        day=row["Day"],
        features=features
    )

# Create temporal edges
for student in df["Student_ID"].unique():

    student_data = df[df["Student_ID"] == student]

    node_ids = student_data.index.tolist()

    for i in range(len(node_ids)-1):

        G.add_edge(
            node_ids[i],
            node_ids[i+1]
        )

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

