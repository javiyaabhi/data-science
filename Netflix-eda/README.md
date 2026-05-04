# Netflix Data Analysis (EDA)

## 🎯 Problem Statement
The goal of this project is to analyze the Netflix dataset to understand content trends, growth patterns, and geographic contributions. By turning raw data into actionable insights, we aim to answer questions such as:
- Is Netflix shifting its focus from Movies to TV Shows?
- Which countries are the primary contributors to Netflix's library?
- How has the volume of content added changed over the years?

## 📊 Key Questions
- **Content Growth**: How has the number of titles added per year evolved?
- **Content Type**: What is the ratio between Movies and TV Shows?
- **Geographic Impact**: Which countries produce the most content?

## 💡 Key Insights
- **Aggressive Expansion**: Content volume saw a significant spike after 2015, indicating Netflix's global scaling strategy.
- **Movie Dominance**: Movies still make up the majority of the library, but TV Shows have seen faster relative growth in recent years.
- **Top Contributors**: The US and India remain the leading content producers, followed by the UK and Canada.

## 🛠️ Tech Stack
- **Languages**: Python
- **Libraries**: Pandas, NumPy, Matplotlib, Seaborn
- **Dashboard**: Streamlit
- **Environment**: uv

## 📁 Project Structure
```text
netflix-eda/
│
├── data/
│   ├── raw/            # Original dataset (netflix_titles.csv)
│   └── processed/      # Cleaned and prepared data
│
├── src/
│   ├── data_cleaning.py # Modular cleaning logic
│   ├── analysis.py      # Statistical calculations
│   └── visualization.py # Plotting functions
│
├── app/
│   └── streamlit_app.py # Interactive dashboard
│
├── main.py              # Pipeline orchestrator
├── requirements.txt
└── README.md
```

## 🚀 How to Run
1. **Setup Environment**:
   ```bash
   uv venv
   .venv\Scripts\activate
   uv pip install -r requirements.txt
   ```
2. **Run Pipeline**:
   ```bash
   python main.py
   ```
3. **Launch Dashboard**:
   ```bash
   streamlit run app/streamlit_app.py
   ```

## 📈 Demo
(Screenshots of the dashboard and plots can be found in the `outputs/` directory)
