import os
from src.data_cleaning import load_data, clean_data, save_data
from src.analysis import content_type_distribution, content_growth, top_countries
from src.visualization import plot_content_type_static, plot_growth_static, plot_top_countries_static

def main():
    # Paths
    raw_data_path = 'data/raw/netflix_titles.csv'
    processed_data_path = 'data/processed/netflix_cleaned.csv'
    output_dir = 'outputs/plots'
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("Loading data...")
    df = load_data(raw_data_path)
    
    print("Cleaning data...")
    df_cleaned = clean_data(df)
    
    print("Saving cleaned data...")
    save_data(df_cleaned, processed_data_path)
    
    print("Performing analysis...")
    type_dist = content_type_distribution(df_cleaned)
    growth = content_growth(df_cleaned)
    countries = top_countries(df_cleaned)
    
    print("Generating visualizations...")
    plot_content_type_static(type_dist, os.path.join(output_dir, 'content_type_dist.png'))
    plot_growth_static(growth, os.path.join(output_dir, 'content_growth.png'))
    plot_top_countries_static(countries, os.path.join(output_dir, 'top_countries.png'))
    
    print("EDA Complete! Check the 'outputs/plots' folder for results.")

if __name__ == "__main__":
    main()
