from pathlib import Path
import pandas as pd, numpy as np

def main():
    rng=np.random.default_rng(7)
    n=5000
    accounts=pd.DataFrame({
      "account_id":range(1,n+1),
      "customer_id":rng.integers(1,2000,n),
      "balance":rng.normal(5000,3000,n).round(2),
      "currency":rng.choice(["GBP","USD","EUR"],n),
      "status":rng.choice(["ACTIVE","CLOSED",None],n,p=[.94,.05,.01])
    })
    transactions=pd.DataFrame({
      "transaction_id":range(1,15001),
      "account_id":rng.integers(1,n+1,15000),
      "amount":rng.normal(100,250,15000).round(2),
      "transaction_date":pd.to_datetime("2025-01-01")+pd.to_timedelta(rng.integers(0,365,15000),unit="D")
    })
    p=Path("data/raw"); p.mkdir(parents=True,exist_ok=True)
    accounts.to_csv(p/"accounts.csv",index=False); transactions.to_csv(p/"transactions.csv",index=False)

if __name__=="__main__": main()
