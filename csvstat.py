#!/usr/bin/env python3
"""CSV statistics — column stats, histograms, summaries."""
import csv, sys, argparse, statistics
def main():
    p = argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("-c", "--column")
    a = p.parse_args()
    reader = csv.DictReader(open(a.file))
    rows = list(reader)
    if not rows: print("Empty"); return
    cols = a.column.split(",") if a.column else rows[0].keys()
    for col in cols:
        vals = [r.get(col, "") for r in rows]
        nums = []
        for v in vals:
            try: nums.append(float(v))
            except: pass
        print(f"\n=== {col} ===")
        print(f"  Count: {len(vals)}, Non-empty: {sum(1 for v in vals if v)}")
        if nums:
            print(f"  Min: {min(nums)}, Max: {max(nums)}")
            print(f"  Mean: {statistics.mean(nums):.2f}, Median: {statistics.median(nums):.2f}")
            if len(nums) > 1: print(f"  StdDev: {statistics.stdev(nums):.2f}")
        else:
            unique = len(set(vals))
            print(f"  Unique: {unique}")
            if unique <= 10:
                from collections import Counter
                for v, c in Counter(vals).most_common(): print(f"    {v}: {c}")
if __name__ == "__main__": main()
