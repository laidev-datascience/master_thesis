import pandas as pd
from src.config import RAW_DATA

import pandas as pd
from src.config import RAW_DATA

def load_data(filename, **kwargs):
    """
    Load a CSV or Excel file from data/raw and return a DataFrame.

    Parameters
    ----------
    filename : str
        File name including extension (.csv, .xlsx, .xls)
    **kwargs
        Additional arguments passed to pandas reader.

    Returns
    -------
    pd.DataFrame
    """
    
    file_path = RAW_DATA / filename

    if filename.endswith(".csv"):
        return pd.read_csv(file_path, **kwargs)

    elif filename.endswith((".xlsx", ".xls")):
        return pd.read_excel(file_path, **kwargs)

    else:
        raise ValueError(
            f"Unsupported file format: {filename}. "
            "Supported formats: .csv, .xlsx, .xls"
        )


def rename_columns(df, column_mapping):
    """
    Rename DataFrame columns using a dictionary.

    Parameters
    ----------
    df : pd.DataFrame
    column_mapping : dict

    Returns
    -------
    pd.DataFrame
    """
    return df.rename(columns=column_mapping)

