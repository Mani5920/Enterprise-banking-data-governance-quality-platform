import pandas as pd

def evaluate_accounts(df: pd.DataFrame) -> pd.DataFrame:
    checks=[]
    checks.append({"rule":"account_id_not_null","passed":int(df.account_id.notna().sum()),"failed":int(df.account_id.isna().sum())})
    checks.append({"rule":"account_id_unique","passed":int(~df.account_id.duplicated().sum()),"failed":int(df.account_id.duplicated().sum())})
    checks.append({"rule":"status_valid","passed":int(df.status.isin(["ACTIVE","CLOSED"]).sum()),"failed":int((~df.status.isin(["ACTIVE","CLOSED"])).sum())})
    checks.append({"rule":"currency_valid","passed":int(df.currency.isin(["GBP","USD","EUR"]).sum()),"failed":int((~df.currency.isin(["GBP","USD","EUR"])).sum())})
    return pd.DataFrame(checks)
