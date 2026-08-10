"""光和サービス — 海外駐在手当（デモ用ダミー）。"""


def compute_allowance(country: str, base: float) -> float:
    rates = {"SG": 0.15, "TH": 0.10}
    return base * rates.get(country, 0.0)
