from src.preprocess import load_and_clean_data, feature_engineering
from src.analysis import basic_analysis, visualize, group_analysis, generate_insights

def main():
    print("===== STUDENT PERFORMANCE ANALYSIS =====")

    path = "data/student_dataset.csv"

    # Step 1: Load & Clean
    df = load_and_clean_data(path)

    # Step 2: Feature Engineering
    df = feature_engineering(df)

    # Step 3: Analysis
    basic_analysis(df)
    group_analysis(df)
    visualize(df)

    # Step 4: Insights (MANDATORY)
    generate_insights(df)

    print("\nProject Completed Successfully!")

if __name__ == "__main__":
    main()