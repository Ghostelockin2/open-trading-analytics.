
def calculate_sma(prices, period):
    """Calculate a simple moving average."""

    if period <= 0:
        raise ValueError("Period must be positive")

    if len(prices) < period:
        raise ValueError("Not enough prices")

    return sum(prices[-period:]) / period


if __name__ == "__main__":
    prices = [100, 102, 101, 105, 107, 110]

    print("SMA:", calculate_sma(prices, 5))

