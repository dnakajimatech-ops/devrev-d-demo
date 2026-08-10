"""光和サービス — 法定超割増 30%（デモ用ダミー）。"""

# 設定キー参照: premium.ot_rate（標準0.25）を会社上書き
KOWA_OT_RATE = 0.30


def resolve_ot_rate(company: str, standard_rate: float = 0.25) -> float:
    if company == "kowa":
        return KOWA_OT_RATE
    return standard_rate
