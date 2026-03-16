#!/usr/bin/env python3
"""Huffman coding — compress and decompress text."""
import heapq, json, argparse, collections
def build_tree(freq):
    heap=[[f,[c,None,None]] for c,f in freq.items()]
    heapq.heapify(heap)
    while len(heap)>1:
        a=heapq.heappop(heap); b=heapq.heappop(heap)
        heapq.heappush(heap,[a[0]+b[0],["",a[1],b[1]]])
    return heap[0][1] if heap else None
def build_codes(node, prefix="", codes=None):
    if codes is None: codes={}
    if node[1] is None and node[2] is None: codes[node[0]]=prefix or "0"; return codes
    if node[1]: build_codes(node[1], prefix+"0", codes)
    if node[2]: build_codes(node[2], prefix+"1", codes)
    return codes
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encode"); a.add_argument("file")
    a=sub.add_parser("analyze"); a.add_argument("file")
    args=p.parse_args()
    text=open(args.file).read()
    freq=collections.Counter(text)
    tree=build_tree(freq)
    codes=build_codes(tree) if tree else {}
    if args.cmd=="analyze":
        orig=len(text)*8
        comp=sum(freq[c]*len(codes[c]) for c in codes)
        print(f"Original: {orig} bits ({len(text)} chars)")
        print(f"Compressed: {comp} bits")
        print(f"Ratio: {comp/orig:.2%}")
        print(f"\nCode table:")
        for c in sorted(codes, key=lambda x: len(codes[x])):
            display=repr(c) if c in '\n\t\r ' else c
            print(f"  {display}: {codes[c]} ({len(codes[c])} bits)")
    elif args.cmd=="encode":
        encoded="".join(codes[c] for c in text)
        print(encoded)
if __name__ == "__main__": main()
