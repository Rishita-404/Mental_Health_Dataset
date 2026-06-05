# GraphSAGE_model.py

from Temp_Graph_firstN import G, df

import torch
import torch.nn.functional as F
from torch_geometric.utils import from_networkx
from torch_geometric.nn import SAGEConv
from sklearn.preprocessing import LabelEncoder

# Encode categorical columns
categorical_cols = [
    "Facial_Emotion",
    "Time_Block",
    "Activity_Context"
]

for col in categorical_cols:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col].astype(str))

# Create feature matrix
feature_cols = [
    col for col in df.columns
    if col not in ["Student_ID", "Day","Mental_Health_Risk"]
]

x = torch.tensor(
    df[feature_cols].values,
    dtype=torch.float
)

#create labels
y = torch.tensor(
    df["Mental_Health_Risk"].values,
    dtype=torch.long
)

# Convert graph
data = from_networkx(G)
data.x = x

class GraphSAGE(torch.nn.Module):
    def __init__(self):
        super().__init__()

        self.sage1 = SAGEConv(19, 64)
        self.sage2 = SAGEConv(64, 32)

        self.classifier=torch.nn.linear

    def forward(self, x, edge_index):
        x = self.sage1(x, edge_index)
        x = F.relu(x)

        x = self.sage2(x, edge_index)

        return x
    
model = GraphSAGE()

embeddings = model(data.x, data.edge_index)

print(embeddings.shape)    
# print(embeddings[0])
# print(df.columns.tolist())

# print(df["Mental_Health_Risk"].unique())
# print(df["Mental_Health_Risk"].value_counts())

# print(y.shape)