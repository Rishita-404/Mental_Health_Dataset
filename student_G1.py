import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("mental_health_multimodal.csv")

# Select only Student 1
student1 = df[df["Student_ID"] == 1]

# Sort by day
student1 = student1.sort_values("Day")

# Create graph
G = nx.DiGraph() #DiGraph=creates directed graph

# Create nodes
for _, row in student1.iterrows():
    day = int(row["Day"])

    G.add_node(
        day,
        label=f"Day {day}"
    )

# Create temporal edges
days = student1["Day"].tolist()

for i in range(len(days) - 1):
    G.add_edge(days[i], days[i + 1])

# Draw graph
plt.figure(figsize=(15, 3))

pos = {day: (day, 0) for day in days}

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1500,
    arrows=True,
)

plt.title("Temporal Graph for Student 1")
plt.show()


#shows how data is stored in each node

# feature_cols = [
#     col for col in student1.columns
#     if col not in ["Student_ID", "Day"]
# ]
# for _, row in student1.iterrows():

#     day = int(row["Day"])

#     features = row[feature_cols].to_dict()

#     G.add_node(
#         day,
#         features=features
#     )
#     print(G.nodes[1]["features"])