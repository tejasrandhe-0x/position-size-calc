"""Position size calculator: how many units to buy so that a stop-loss
hit loses no more than a fixed percentage of the account."""


def position_size(account: float, risk_pct: float, entry: float, stop: float) -> int:
    """Return the number of units to trade.

    account   -- account balance
    risk_pct  -- percent of account willing to lose (e.g. 1 for 1%)
    entry     -- planned entry price
    stop      -- stop-loss price
    """
    if entry <= 0 or stop <= 0:
        raise ValueError("prices must be positive")
    risk_per_unit = abs(entry - stop)
    if risk_per_unit == 0:
        raise ValueError("entry and stop must differ")
    max_loss = account * risk_pct / 100
    return int(max_loss // risk_per_unit)


if __name__ == "__main__":
    print(position_size(account=10_000, risk_pct=1, entry=50.0, stop=48.0))  # 50
