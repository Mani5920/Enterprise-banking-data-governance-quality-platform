from pathlib import Path
import pandas as pd
from src.quality import evaluate_accounts

def main():
    raw=Path("data/raw")
    if not (raw/"accounts.csv").exists():
        from src.generate_data import main as g; g()
    accounts=pd.read_csv(raw/"accounts.csv")
    tx=pd.read_csv(raw/"transactions.csv")
    report=evaluate_accounts(accounts)
    out=Path("data/output"); out.mkdir(parents=True,exist_ok=True)
    report["score"]=report["passed"]/(report["passed"]+report["failed"])*100
    report.to_csv(out/"data_quality_report.csv",index=False)
    recon=tx.groupby("account_id",as_index=False).amount.sum().rename(columns={"amount":"transaction_net"})
    recon.merge(accounts[["account_id","balance"]],on="account_id",how="left").to_csv(out/"reconciliation.csv",index=False)
    print(report)
if __name__=="__main__": main()
