import pandas as pd

def load_and_clean_data(path):
    # Load dataset
    df = pd.read_csv(path)

    # Check missing values
    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    # Fill missing values
    df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
    df['StudyHours'] = df['StudyHours'].fillna(df['StudyHours'].median())
    df['Attendance'] = df['Attendance'].fillna(df['Attendance'].median())

    # Remove outliers
    df = df[(df['StudyHours'] <= 15) & (df['Marks'] <= 100)]

    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())

    return df


def feature_engineering(df):
    # Performance column
    def performance(marks):
        if marks >= 80:
            return "Excellent"
        elif marks >= 60:
            return "Good"
        else:
            return "Needs Improvement"

    df['Performance'] = df['Marks'].apply(performance)

    # Effort Score
    df['EffortScore'] = df['StudyHours'] * df['Attendance']

    return df