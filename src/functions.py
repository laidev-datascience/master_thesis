import pandas as pd
from src.config import RAW_DATA
from pathlib import Path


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



def load_births_by_years(
    start_year: int = 2015,
    end_year: int = 2025,
    data_dir: str | Path = "data/raw"
) -> pd.DataFrame:
    """
    Load and concatenate all birth files from start_year to end_year.

    Parameters
    ----------
    start_year : int
        First year to load.
    end_year : int
        Last year to load.
    data_dir : str | Path
        Directory containing the files.

    Returns
    -------
    pd.DataFrame
        Combined dataframe containing all years.
    """
    
    data_dir = Path(data_dir)
    dfs = []

    for year in range(start_year, end_year + 1):
        file_path = data_dir / f"{year}_pad_nai_mdbas.csv"

        df = pd.read_csv(file_path)
        dfs.append(df)

    return pd.concat(dfs, ignore_index=True)

def load_births_by_years_aggregated(
    start_year: int = 2015,
    end_year: int = 2025,
    data_dir: str | Path = "data/raw"
) -> pd.DataFrame:
    """
    Load all birth files and aggregate births by neighbourhood for each year.

    Returns
    -------
    pd.DataFrame
        Columns:
        - year
        - neighbourhood
        - births
    """

    data_dir = Path(data_dir)
    dfs = []

    for year in range(start_year, end_year + 1):
        file_path = data_dir / f"{year}_pad_nai_mdbas.csv"

        df = pd.read_csv(file_path)

        # Convert births column to numeric
        df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce")

        # Aggregate births by neighbourhood
        df_agg = (
            df.groupby("Nom_Barri", as_index=False)
              .agg({"Valor": "sum"})
              .rename(columns={
                  "Nom_Barri": "neighbourhood",
                  "Valor": "value"
              })
        )


        df_agg["year"] = year

        dfs.append(df_agg)

    return pd.concat(dfs, ignore_index=True)