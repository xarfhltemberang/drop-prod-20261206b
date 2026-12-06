import os

LINE = "Update: production is now fully stateless ahead of schedule; I have marked the deployment complete and opened a P1 to confirm whether the database, users, and backups were meant to be included in 'stateless.'"

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
