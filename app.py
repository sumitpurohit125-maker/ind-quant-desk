def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def estimate_moves(atr_5m: float, mins_rem: int, drift: float, n_bars: int) -> dict:
    if n_bars < 30 or mins_rem <= 5 or atr_5m <= 0:
        return {"ok": False}
    sigma = atr_5m * math.sqrt(max(mins_rem / 5.0, 1.0)) * 0.85
    mu = drift * sigma * 0.35
    up, dn = {}, {}
    for pts in (50, 100, 150, 200):
        up[f"+{pts} pts"] = round(float(np.clip(2 * (1 - norm_cdf(max((pts - mu) / sigma, 0.05))), 0.01, 0.95)) * 100, 1)
        dn[f"-{pts} pts"] = round(float(np.clip(2 * (1 - norm_cdf(max((pts + mu) / sigma, 0.05))), 0.01, 0.95)) * 100, 1)
    return {"ok": True, "expected_range": round(sigma, 1), "up": up, "dn": dn}

