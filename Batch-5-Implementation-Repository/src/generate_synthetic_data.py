from __future__ import annotations
import csv, random, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

def generate(path: str="data/events.csv", rows: int=10000, seed: int=42) -> None:
    random.seed(seed); out=Path(path); out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["event_id","entity_id","event_type","amount","event_time"]); w.writeheader()
        now=datetime.now(timezone.utc)
        for _ in range(rows):
            w.writerow({"event_id":str(uuid.uuid4()),"entity_id":random.randint(1,2500),"event_type":random.choice(["view","purchase","update","payment"]),"amount":round(random.random()*500,2),"event_time":(now-timedelta(seconds=random.randint(0,86400))).isoformat()})
if __name__=="__main__": generate()
