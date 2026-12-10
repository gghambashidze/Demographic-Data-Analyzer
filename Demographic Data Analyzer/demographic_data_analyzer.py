import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv("adult.data.csv")

    # 1. How many of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    # 4 & 5. Percentage with and without advanced education making >50K
    advanced_degrees = ["Bachelors", "Masters", "Doctorate"]
    higher_education = df[df["education"].isin(advanced_degrees)]
    lower_education = df[~df["education"].isin(advanced_degrees)]

    higher_education_rich = round(
        (higher_education["salary"] == ">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        (lower_education["salary"] == ">50K").mean() * 100, 1
    )

    # 6. What is the minimum number of hours a person works per week?
    min_work_hours = int(df["hours-per-week"].min())

    # 7. What percentage of people working minimum hours earn >50K?
    min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_percentage = round(
        (min_workers["salary"] == ">50K").mean() * 100, 1
    )

    # 8. What country has the highest percentage of people that earn >50K and what is that percentage?
    country_totals = df.groupby("native-country")["salary"].count()
    country_rich = (
        df[df["salary"] == ">50K"].groupby("native-country")["salary"].count()
    )
    country_rich_pct = (country_rich / country_totals * 100).dropna()

    highest_earning_country = country_rich_pct.idxmax()
    highest_earning_country_percentage = round(
        float(country_rich_pct.loc[highest_earning_country]), 1
    )

    # 9. Identify the most popular occupation for those who earn >50K in India.
    india_rich_occupations = df[
        (df["native-country"] == "India") & (df["salary"] == ">50K")
    ]["occupation"]
    top_IN_occupation = india_rich_occupations.value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(
            f"Percentage with higher education that earn >50K: {higher_education_rich}%"
        )
        print(
            f"Percentage without higher education that earn >50K: {lower_education_rich}%"
        )
        print(f"Min work time: {min_work_hours} hours/week")
        print(
            f"Percentage of rich among those who work fewest hours: {rich_percentage}%"
        )
        print("Country with highest percentage of rich:", highest_earning_country)
        print(
            f"Highest percentage of rich people in country: {highest_earning_country_percentage}%"
        )
        print("Top occupations in India:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }