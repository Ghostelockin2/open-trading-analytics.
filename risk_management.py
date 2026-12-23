
def calculate_position_size(
    account_balance,
    risk_percentage,
    entry_price,
    stop_loss
):
    """Calculate position size based on account risk."""

    if account_balance <= 0:
        raise ValueError("Balance must be positive")

    if not 0 < risk_percentage <= 100:
        raise ValueError("Risk percentage must be between 0 and 100")

    distance = abs(entry_price - stop_loss)

    if distance == 0:
        raise ValueError("Entry and stop loss must differ")

    risk_amount = account_balance * risk_percentage / 100

    return risk_amount / distance


if __name__ == "__main__":
    size = calculate_position_size(
        account_balance=10000,
        risk_percentage=1,
        entry_price=100,
        stop_loss=95
    )

    print(f"Position size: {size:.2f} units")

