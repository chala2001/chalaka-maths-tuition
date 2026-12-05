"""Write src/data/library.json containing only docs whose PDF is tracked/staged in git (safe partial publish)."""
import json, subprocess, sys
tracked = set(subprocess.run(["git", "ls-files", "public/pdfs"], capture_output=True, text=True).stdout.split())
lib = json.load(open("src/data/library.json", encoding="utf-8"))
keep = [d for d in lib if ("public" + d["file"]) in tracked]
json.dump(keep, open("src/data/library.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open("src/data/library.json", "a", encoding="utf-8").write("\n")
print(f"library.json: {len(keep)} of {len(lib)} docs kept")
