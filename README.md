# position-size-calc

Calculates how many units to trade so that hitting your stop-loss loses at most a fixed percentage of your account.

    units = (account * risk_pct / 100) / |entry - stop|

## Usage

    python3 position_size.py
    python3 -m unittest -v
