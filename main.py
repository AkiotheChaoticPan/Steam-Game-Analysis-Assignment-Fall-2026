import pandas as pd
from analysis import *
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter


def load_data():
    return pd.read_csv("steam_games.csv")

def main():
    df = load_data()

    # remove bundles --> bundles are removed because its the price of multiple games heavily discounted, in the csv file
    # bundles have NaN or other values instead of a price, that price is instead held in discount_price
    df = df[df["types"] != "bundle"]

    # only prices formatted in dollars
    df = df[
        df["original_price"].astype("string").str.strip().str.startswith("$", na=False)
    ]

    # prices from string to numbers
    df["original_price"] = pd.to_numeric(
        df["original_price"].str.replace("$", "", regex=False)
                            .str.replace(",", "", regex=False),
        errors="coerce"
    )
    df["discount_price"] = pd.to_numeric(
        df["discount_price"].astype("string").str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    # remove rows without discount prices
    df = df.dropna(subset=["discount_price"])

    # remove missing and free prices (Nan, Free to Play, Free Trial..
    df = df.dropna(subset=["original_price"])
    df = df[df["original_price"] > 0]

    # remove discount prices that are larger than original price
    df = df[df["discount_price"] <= df["original_price"]]

    # calculate statistics
    avg_price(df)
    com_genre(df)
    price_out(df)

    plt.scatter(df["original_price"], df["discount_price"])

    plt.title("Original Price vs. Discount Price")
    plt.xlabel("Original Price ($)")
    plt.ylabel("Discount Price ($)")
    #plt.xlim(0, 100)
    #plt.ylim(0, 100)

    # format axis values as dollars
    plt.gca().xaxis.set_major_formatter(
        StrMethodFormatter('${x:,.2f}')
    )
    plt.gca().yaxis.set_major_formatter(
        StrMethodFormatter('${x:,.2f}')
    )

    plt.show()

if __name__ == "__main__":
    main()
