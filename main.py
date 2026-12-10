import wbgapi as wb

INDICATOR = "SP.DYN.LE00.IN"
INDICATOR_NAME = "Life expectancy at birth, total (years)"
FILE_NAME = "life_expectancy.txt"


def get_country_codes():
    """Return the IDs of real countries only (no regions or income groups)."""
    country_codes = set()
    for economy in wb.economy.list():
        if not economy["aggregate"]:
            country_codes.add(economy["id"])
    return country_codes


def download_indicator():
    """Download the most recent value per country and return it as a dict."""
    countries = get_country_codes()
    df = wb.data.DataFrame(INDICATOR, economy=countries, mrnev=1, labels=True)
    df = df.dropna(subset=[INDICATOR])
    data = dict(zip(df["Country"], df[INDICATOR]))
    return data


def write_text_file(data):
    """Write one row per country: name,value."""
    with open(FILE_NAME, "w") as file:
        for country, value in sorted(data.items()):
            file.write(f"{country},{round(value, 2)}\n")
    print(f"Wrote {len(data)} countries to {FILE_NAME}")


def main():
    print(f"Downloading: {INDICATOR_NAME}")
    data = download_indicator()
    write_text_file(data)


if __name__ == "__main__":
    main()
