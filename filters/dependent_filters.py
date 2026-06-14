from database.db import fetch_all


def get_models(make):

    if make == "All":
        query = """
        SELECT DISTINCT model
        FROM cars
        ORDER BY model
        """

        df = fetch_all(query)

    else:

        query = """
        SELECT DISTINCT model
        FROM cars
        WHERE make=?
        ORDER BY model
        """

        df = fetch_all(query, [make])

    return ["All"] + df["model"].tolist()


def get_variants(make, model):

    if model == "All":

        query = """
        SELECT DISTINCT variant
        FROM cars
        WHERE make=?
        ORDER BY variant
        """

        df = fetch_all(query, [make])

    else:

        query = """
        SELECT DISTINCT variant
        FROM cars
        WHERE make=? and model=?
        ORDER BY variant
        """

        df = fetch_all(
            query,
            [make, model]
        )

    return ["All"] + df["variant"].tolist()