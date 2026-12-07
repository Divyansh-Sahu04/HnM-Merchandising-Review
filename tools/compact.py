"""Convert Kaggle's raw H&M CSVs into the compact files the pipeline reads.

transactions_train.csv is 3.5 GB because every row repeats a 64-character customer id.
This replaces that id with the customer's row number in customers.csv and stores dates as
day numbers, which shrinks the data to about 170 MB of parquet and lets 31.8M rows fit in
a few hundred MB of memory. Runs in about 2 minutes on a laptop with 3 GB of free RAM.

Usage:  python tools/compact.py <folder with the Kaggle CSVs>
Writes: data/raw/tx_part_00.parquet ... tx_part_07.parquet, customers.parquet, articles.csv
"""
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

src = Path(sys.argv[1])
out = Path(__file__).resolve().parents[1] / "data" / "raw"
out.mkdir(parents=True, exist_ok=True)


def find(name):
    hits = list(src.rglob(name))
    if not hits:
        sys.exit(f"{name} not found under {src}")
    return hits[0]


cust = pd.read_csv(find("customers.csv"))
cmap = pd.Series(np.arange(len(cust), dtype=np.int32), index=cust.customer_id.to_numpy())
cust.insert(0, "cust_idx", np.arange(len(cust), dtype=np.int32))
cust.drop(columns="customer_id").to_parquet(out / "customers.parquet", index=False)
shutil.copy(find("articles.csv"), out / "articles.csv")

epoch = np.datetime64("2018-09-20")
reader = pd.read_csv(find("transactions_train.csv"), chunksize=4_000_000,
                     dtype={"article_id": np.int32, "price": np.float32, "sales_channel_id": np.int8})
for i, ch in enumerate(reader):
    part = pd.DataFrame({
        "day": (pd.to_datetime(ch.t_dat).to_numpy().astype("datetime64[D]") - epoch).astype(np.int16),
        "cust_idx": cmap.reindex(ch.customer_id).to_numpy().astype(np.int32),
        "article_id": ch.article_id.to_numpy(),
        "price": ch.price.to_numpy(),
        "channel": ch.sales_channel_id.to_numpy()})
    part.to_parquet(out / f"tx_part_{i:02d}.parquet", index=False, compression="zstd")
    print(f"part {i}: {len(part):,} rows", flush=True)
print("Done. Now run: python run_all.py")
