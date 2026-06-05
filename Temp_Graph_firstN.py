import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

df = pd.read_csv("mental_health_multimodal.csv")
df = df.sort_values(["Student_ID", "Day"])

G = nx.DiGraph() #creates an empty Directed graph initially node and edge being 0

# Feature columns
feature_cols = [
    col for col in df.columns
    if col not in ["Student_ID", "Day"]
]

# Create nodes
for idx, row in df.iterrows():
    features = row[feature_cols].to_dict()
    node_id=idx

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
        G.add_edge(node_ids[i], node_ids[i+1])




# --------------------
# VISUALIZE ONLY FIRST N No. of STUDENTS
# --------------------

# N=int(input("Enter no. of students: "))        
# sub_nodes = []
# for student in range(N+1):

#     temp = df[df["Student_ID"] == student]
#     sub_nodes.extend(temp.index.tolist())

# H = G.subgraph(sub_nodes)

# plt.figure(figsize=(15,6))

# pos = {}

# for student in range(N+1):

#     temp = df[df["Student_ID"] == student]

#     for _, row in temp.iterrows():

#         node_id = row.name

#         pos[node_id] = (
#             row["Day"],      # x-axis
#             -student         # y-axis
#         )

# nx.draw(
#     H,
#     pos,
#     with_labels=True,
#     node_size=300,
#     arrows=True,
#     font_size=8,
#     font_color="white",
#     node_color="purple",
# )

# plt.title(f"Temporal Graph of First  {N} Students")
# plt.show()

# print(G.nodes[0])