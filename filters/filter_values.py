from database.db import fetch_all


def get_unique_values(column):

    query = f"""
    SELECT DISTINCT {column}
    FROM cars
    WHERE {column} IS NOT NULL
    ORDER BY {column}
    """

    df = fetch_all(query)

    values = df[column].tolist()

    return ["All"] + values