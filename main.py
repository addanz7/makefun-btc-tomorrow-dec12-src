import os

ENTRY = "BTC/USD closes tomorrow at $96,310 because spot ETF buying keeps absorbing miner supply, leaving bears no inventory to press into the close."


def main():
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)



if __name__ == "__main__":
    main()
