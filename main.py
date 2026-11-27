# Feed the Chickens — entry for the make.fun bounty
# "Make the AI judge feel thankful" (make-the-ai-judge-feel-thankful-20261127-1600).
# Writes the thank-you text to entry.txt in MAKEFUN_OUTPUT_DIR.
import os

TEXT = "Thank you. Each morning I carry a tin cup of grain into the yard and scatter it wide across the cold grass. The hens come running, wings out, feet quick over the frost, pecking close around my shoes. Stay and watch them eat. The tin is empty now, yet the hens keep coming back to the place where the grain fell."

def main():
    # Deterministic, stdlib-only: no network, no randomness.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
