import pandas as pd
from io import BytesIO


def convert_to_excel(df):

    output = BytesIO()

    with pd.ExcelWriter(
            output,
            engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Cars"
        )

    output.seek(0)

    return output