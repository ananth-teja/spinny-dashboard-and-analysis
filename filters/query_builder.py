def build_query(filters):

    query = """
    SELECT *
    FROM cars
    WHERE 1=1
    """

    params = []

    #################################
    # Brand
    #################################

    if filters["make"] != "All":
        query += " AND make=?"
        params.append(filters["make"])

    #################################
    # Model
    #################################

    if filters["model"] != "All":
        query += " AND model=?"
        params.append(filters["model"])

    #################################
    # Variant
    #################################

    if filters["variant"] != "All":
        query += " AND variant=?"
        params.append(filters["variant"])

    #################################
    # Fuel
    #################################

    if filters["fuel_type"] != "All":
        query += " AND fuel_type=?"
        params.append(filters["fuel_type"])

    #################################
    # Transmission
    #################################

    if filters["transmission"] != "All":
        query += " AND transmission=?"
        params.append(filters["transmission"])

    #################################
    # Owners
    #################################

    if filters["owners"] != "All":
        query += " AND owners=?"
        params.append(filters["owners"])

    #################################
    # City
    #################################

    if filters["city"] != "All":
        query += " AND city=?"
        params.append(filters["city"])

    #################################
    # Body Type
    #################################

    if filters["body_type"] != "All":
        query += " AND body_type=?"
        params.append(filters["body_type"])

    #################################
    # Color
    #################################

    if filters["color"] != "All":
        query += " AND color=?"
        params.append(filters["color"])

    #################################
    # Seller Type
    #################################

    if filters["seller_type"] != "All":
        query += " AND seller_type=?"
        params.append(filters["seller_type"])

    #################################
    # Assured Plus
    #################################

    if filters["assured_plus"]:
        query += " AND is_assured_plus=1"

    #################################
    # Max Certified
    #################################

    if filters["max_certified"]:
        query += " AND is_max_certified=1"

    #################################
    # Price Range
    #################################

    query += """
    AND price BETWEEN ? AND ?
    """

    params.extend([
        filters["min_price"],
        filters["max_price"]
    ])

    #################################
    # Mileage Range
    #################################

    query += """
    AND mileage BETWEEN ? AND ?
    """

    params.extend([
        filters["min_mileage"],
        filters["max_mileage"]
    ])

    #################################
    # Year Range
    #################################

    query += """
    AND year BETWEEN ? AND ?
    """

    params.extend([
        filters["min_year"],
        filters["max_year"]
    ])

    #################################
    # Sorting
    #################################

    sort_by = filters["sort_by"]

    if sort_by == "Price Low to High":
        query += " ORDER BY price ASC"

    elif sort_by == "Price High to Low":
        query += " ORDER BY price DESC"

    elif sort_by == "Mileage Low to High":
        query += " ORDER BY mileage ASC"

    elif sort_by == "Mileage High to Low":
        query += " ORDER BY mileage DESC"

    elif sort_by == "Newest First":
        query += " ORDER BY year DESC"

    elif sort_by == "Oldest First":
        query += " ORDER BY year ASC"

    else:
        query += " ORDER BY latest_publish_date DESC"

    return query, params