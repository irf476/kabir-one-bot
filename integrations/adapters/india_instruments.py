"""
India instrument mapping — NSE Currency + MCX Gold/Crude.

Security ID yahan INVENT nahi ki gayi hai. Dhan scrip master
(https://images.dhan.co/api-data/api-scrip-master-detailed.csv) se
har contract month ki asal securityId resolve karni hogi, kyunki
expiry badalte hi ID badal jati hai. Mapping sirf segment, lot aur
quote unit batati hai; order se pehle resolve_security_id() se
scrip master row milna anivarya hai, warna order BLOCK.

Lot/quote jaankari (12 Dec 2026 jaanch, badal sakti hai — order se
pehle exchange contract specification se dobara confirm karo):
  NSE Currency: USDINR/EURINR/GBPINR lot 1,000 units, JPYINR 100,000 yen
  MCX: GOLD 1 kg (quote per 10g), GOLDM 100g, CRUDEOIL 100 barrel,
       CRUDEOILM 10 barrel (quote per barrel)
Offshore XAUUSD/CFD is suchi mein hai hi nahi — India ke liye band.
"""

from __future__ import annotations

# symbol -> (exchangeSegment Dhan enum, segment naam, lot units, quote)
INDIA_INSTRUMENTS = {
    # NSE Currency derivatives (CDS segment)
    "USDINR": {"segment": "NSE_CURRENCY", "exchange": "NSE", "lot": 1000,
               "quote": "INR per USD", "product": "india_currency"},
    "EURINR": {"segment": "NSE_CURRENCY", "exchange": "NSE", "lot": 1000,
               "quote": "INR per EUR", "product": "india_currency"},
    "GBPINR": {"segment": "NSE_CURRENCY", "exchange": "NSE", "lot": 1000,
               "quote": "INR per GBP", "product": "india_currency"},
    "JPYINR": {"segment": "NSE_CURRENCY", "exchange": "NSE", "lot": 100000,
               "quote": "INR per 100 JPY", "product": "india_currency"},
    # BSE Currency derivatives (BCD segment)
    "USDINR_BSE": {"segment": "BSE_CURRENCY", "exchange": "BSE", "lot": 1000,
                   "quote": "INR per USD", "product": "india_currency"},
    # MCX Commodity
    "GOLD": {"segment": "MCX_COMM", "exchange": "MCX", "lot": 100,
             "quote": "INR per 10g, lot 1kg = 100 quote units",
             "product": "mcx_commodity"},
    "GOLDM": {"segment": "MCX_COMM", "exchange": "MCX", "lot": 10,
              "quote": "INR per 10g, lot 100g = 10 quote units",
              "product": "mcx_commodity"},
    "CRUDEOIL": {"segment": "MCX_COMM", "exchange": "MCX", "lot": 100,
                 "quote": "INR per barrel, lot 100 barrel",
                 "product": "mcx_commodity"},
    "CRUDEOILM": {"segment": "MCX_COMM", "exchange": "MCX", "lot": 10,
                  "quote": "INR per barrel, lot 10 barrel",
                  "product": "mcx_commodity"},
}

# India mein hamesha band — offshore forex/CFD naam aaye to BLOCK.
OFFSHORE_BLOCKED = {"XAUUSD", "XAU_USD", "EURUSD", "GBPUSD", "USDJPY",
                    "BTCUSD_CFD", "US30", "NAS100"}


def lookup(symbol: str) -> dict | None:
    return INDIA_INSTRUMENTS.get((symbol or "").upper())


def is_offshore_blocked(symbol: str) -> bool:
    return (symbol or "").upper() in OFFSHORE_BLOCKED


def resolve_security_id(symbol: str, scrip_rows: list) -> str | None:
    """Scrip master rows (dict list) mein se trading symbol ki securityId.
    Row mein 'SEM_TRADING_SYMBOL'/'SYMBOL_NAME' aur 'SEM_SMST_SECURITY_ID'/
    'SECURITY_ID' jo bhi ho. Na mile to None — order aage nahi badhega."""
    sym = (symbol or "").upper()
    for row in scrip_rows or []:
        names = {str(row.get(k, "")).upper() for k in
                 ("SEM_TRADING_SYMBOL", "SYMBOL_NAME", "SM_SYMBOL_NAME")}
        if sym in names:
            for key in ("SEM_SMST_SECURITY_ID", "SECURITY_ID", "securityId"):
                if row.get(key):
                    return str(row[key])
    return None


def risk_objective_prices(entry_price: float, direction: str,
                          risk_pct: float = 4.0,
                          objective_pct: float = 7.0) -> tuple:
    """Risk 4% / Objective 7% ke hisaab se SL aur Target price.
    Ye parameter hain, munafe ki guarantee nahi."""
    if entry_price <= 0:
        raise ValueError("entry_price > 0 chahiye")
    if direction == "UP":
        return (round(entry_price * (1 - risk_pct / 100.0), 4),
                round(entry_price * (1 + objective_pct / 100.0), 4))
    if direction == "DOWN":
        return (round(entry_price * (1 + risk_pct / 100.0), 4),
                round(entry_price * (1 - objective_pct / 100.0), 4))
    raise ValueError("direction UP ya DOWN")
