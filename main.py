"""Write the late excuse to entry.txt."""
import os
TEXT = "I left on time, but my bus driver stopped to help a duck cross the road, then the whole bus applauded, and honestly I could not be the one to ruin it."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
