#!/usr/bin/env python3
"""Analyse an Apache/Nginx access log: 404 count, top pages, top IPs."""
import re, sys
from collections import Counter
LOG_RE=re.compile(r'^(\S+) \S+ \S+ \[[^\]]+\] "\S+ (\S+)[^"]*" (\d{3})')
def main(path):
    ips,pages=Counter(),Counter(); not_found=total=0
    for line in open(path,errors="ignore"):
        m=LOG_RE.match(line)
        if not m: continue
        total+=1; ip,page,status=m.groups(); ips[ip]+=1; pages[page]+=1
        if status=="404": not_found+=1
    print(f"Total requests: {total}\n404 errors: {not_found}\n\nMost requested pages:")
    for page,count in pages.most_common(5): print(f"  {count:>5}  {page}")
    print("\nTop IP addresses:")
    for ip,count in ips.most_common(5): print(f"  {count:>5}  {ip}")
if __name__=="__main__":
    if len(sys.argv)!=2: print("Usage: python3 log_analyser.py <access.log>"); sys.exit(2)
    main(sys.argv[1])
