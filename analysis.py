
def avg_price(df):
    # calculate average and median game prices
    average = df["original_price"].mean()
    median = df["original_price"].median()

    print("Average game price:", round(average, 2))
    print("Median game price:", round(median, 2))


def com_genre(df):
    # find the most common genre
    common = df["genre"].mode()[0]
    print("Most common genre:", common)


def price_out(df):
    # find prices that are statistical outliers
    Q1 = df["original_price"].quantile(0.25)
    Q3 = df["original_price"].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df["original_price"] < lower_bound) |
        (df["original_price"] > upper_bound)
    ]

    print("Number of price outliers:", len(outliers))
    print("Price outliers:")
    print(outliers[["name","genre", "original_price"]])
