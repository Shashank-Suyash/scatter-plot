import pandas as pd
import plotly.graph_objects as g

# Load the dataset
df = pd.read_csv("data.csv")

# Create scatter plot: X = hours_studied, Y = score
fig = g.Figure(g.Scatter(
    x=df["hours_studied"],
    y=df["score"],
    mode="markers",   # scatter points
    marker=dict(size=10, color="blue")
))

# Add labels and title
fig.update_layout(
    title="Relationship Between Hours Studied and Scores",
    xaxis_title="Hours Studied",
    yaxis_title="Score"
)

fig.show()
