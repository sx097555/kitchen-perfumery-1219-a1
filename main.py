import os

ENTRY = """Inspired-by Black Opium, beginner 30g batch (not the real formula)
Notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh on 0.01g scale into glass bottle:
Perfumer's alcohol 24.00g
Vanilla oil/vanillin solution 1.50g
Black coffee oil/absolute 1.20g
Jasmine oil 0.90g
Orange blossom oil 0.70g
Pear fragrance oil 0.60g
Cedarwood oil 0.50g
Patchouli oil 0.35g
Pink pepper oil 0.25g
Total 30.00g, 20% fragrance (eau de parfum strength).

Mix: Add alcohol, stir vanilla/coffee till dissolved. Add patchouli/cedar, then jasmine/orange blossom, last pear/pink pepper. Cap, shake 1 min.
Macerate dark/cool 2-4 weeks, shake daily week 1; coffee/vanilla deepen, florals soften. Filter if cloudy, rest 48h, label date/ingredients.

Safety: Patch-test 1 drop inner elbow, wait 24h; stop if red/itchy. Keep jasmine/orange blossom at/below these amounts, never undiluted on skin; avoid eyes, broken skin, flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
