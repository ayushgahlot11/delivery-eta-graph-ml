\# Delhivery Network Intelligence \& ETA Optimization



\## Project Overview

This project applies graph theory and machine learning to optimize the line-haul logistics network of Delhivery. By mapping physical transit corridors as a directed graph, this pipeline identifies structural bottlenecks, significantly improves ETA prediction accuracy, and provides an automated framework for optimizing fleet deployment (FTL vs. Carting).



\## Key Achievements

\* \*\*Bottleneck Identification:\*\* Isolated the top 5 national chokepoints (e.g., Gurgaon Bilaspur) using betweenness centrality.

\* \*\*ETA Prediction Lift:\*\* Reduced prediction Mean Absolute Error (MAE) from 54.6 to 44.4 minutes by integrating Node2Vec graph embeddings.

\* \*\*Fleet Optimization:\*\* Built an XGBoost classifier with 93% accuracy to dynamically assign FTL or Carting vehicles based on network topology.



\## Directory Structure

\* `/app/` - Contains the live Streamlit dashboard script (`dashboard.py`).

\* `/data/` - Contains the raw trip data and the processed pipeline outputs.

\* `/models/` - Stores the pre-trained Node2Vec embeddings.

\* `/notebooks/` - Contains the sequential Jupyter notebooks:

&#x20; \* `01\_data\_pipeline.ipynb`: Data parsing and time-window feature engineering.

&#x20; \* `02\_network\_audit.ipynb`: Graph construction, centrality scoring, and bottleneck visualization.

&#x20; \* `03\_eta\_prediction.ipynb`: Baseline vs. Graph-enhanced ETA benchmarking.

&#x20; \* `04\_route\_type\_classifier.ipynb`: FTL vs. Carting deployment optimization.

\* `/reports/` - Contains the final Strategy Memo PDF and generated visualization assets.



\## Setup Instructions

To replicate this environment and run the code locally, ensure you have Python installed, then run the following commands:



1\. Create a virtual environment:

&#x20;  `python -m venv delhivery\_env`



2\. Activate the environment:

&#x20;  \* Windows: `.\\delhivery\_env\\Scripts\\activate`

&#x20;  \* Mac/Linux: `source delhivery\_env/bin/activate`



3\. Install the required dependencies:

&#x20;  `pip install -r requirements.txt`



\## Running the Dashboard

To view the interactive Network Command Center, run the following command in your terminal from the root directory:

`streamlit run app/dashboard.py`

