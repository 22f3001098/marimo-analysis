# 22f3001098@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive data analysis with variable
# dependencies across cells and dynamic markdown output.

import marimo

app = marimo.App()

# -----------------------------------------------------------
# Cell 1: Imports + Data Setup
# -----------------------------------------------------------
# Data flow:
# This cell defines the dataset "df" and passes it to later cells
# for filtering and visualization.
@app.cell
def cell1():
    import pandas as pd
    import numpy as np

    # Create a synthetic dataset
    np.random.seed(0)
    df = pd.DataFrame({
        "x": np.linspace(0, 10, 200),
        "y": np.sin(np.linspace(0, 10, 200)) + np.random.normal(0, 0.2, 200)
    })
    df
    return df


# -----------------------------------------------------------
# Cell 2: Slider Widget
# -----------------------------------------------------------
# Data flow:
# This cell creates a slider whose value is used by Cell 3
# to filter the dataset and update plots/markdown.
@app.cell
def cell2(marimo):
    slider = marimo.ui.slider(start=0, stop=10, step=1, value=5)
    slider
    return slider


# -----------------------------------------------------------
# Cell 3: Dynamic Filtering + Markdown Output
# -----------------------------------------------------------
# Data flow:
# Uses `df` from Cell 1 and `slider` from Cell 2.
# Produces filtered data + dynamic markdown explaining the state.
@app.cell
def cell3(df, slider, marimo):
    value = slider.value

    # Filter data
    filtered = df[df["x"] <= value]

    md = marimo.md(
        f"""
        ## Interactive Analysis  
        **Current slider value:** {value}  

        Number of points shown: **{len(filtered)}**

        The dataset is filtered to include only rows where `x <= {value}`.
        """
    )

    (md, filtered.head())
    return filtered


# -----------------------------------------------------------
# Cell 4: Visualization
# -----------------------------------------------------------
# Data flow:
# Uses the filtered dataset from Cell 3 to create a plot.
@app.cell
def cell4(filtered):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.scatter(filtered["x"], filtered["y"])
    ax.set_title("Filtered Data Visualization")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    fig
    return fig


# -----------------------------------------------------------
# Run App
# -----------------------------------------------------------
if __name__ == "__main__":
    app.run()
