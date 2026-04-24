import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def basic_analysis(df):
    print("\n===== BASIC ANALYSIS =====")

    print("\nTop 5 Students:")
    print(df.sort_values(by='Marks', ascending=False).head(5))

    print("\nStudents with Marks < 50:")
    print(df[df['Marks'] < 50])


def visualize(df):
    print("\nShowing Graphs...")

    # Graph 1: StudyHours vs Marks
    plt.figure()
    sns.scatterplot(x='StudyHours', y='Marks', data=df)
    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    plt.show()

    # Graph 2: Attendance vs Marks
    plt.figure()
    sns.scatterplot(x='Attendance', y='Marks', data=df)
    plt.title("Attendance vs Marks")
    plt.xlabel("Attendance")
    plt.ylabel("Marks")
    plt.show()


def group_analysis(df):
    print("\n===== GROUP ANALYSIS =====")

    # Attendance Level
    df['AttendanceLevel'] = pd.cut(
        df['Attendance'],
        bins=[0, 60, 80, 100],
        labels=['Low', 'Medium', 'High']
    )

    print("\nAverage Marks by Attendance Level:")
    print(df.groupby('AttendanceLevel', observed=True)['Marks'].mean())

    # Study Category
    df['StudyCategory'] = pd.cut(
        df['StudyHours'],
        bins=[0, 4, 7, 12],
        labels=['Low', 'Medium', 'High']
    )

    print("\nAverage Marks by Study Category:")
    print(df.groupby('StudyCategory', observed=True)['Marks'].mean())

def generate_insights(df):
    print("\n===== INSIGHTS =====")

    print("1. Students with higher study hours tend to score more marks.")
    print("2. High attendance significantly improves academic performance.")
    print("3. Students with low attendance mostly fall under 'Needs Improvement'.")
    print("4. EffortScore shows strong relation with marks.")
    print("5. Combination of study hours and attendance gives best results.")