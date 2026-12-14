import os

# One reusable formula (995 chars): face, style and light locks, template
# slots with defaults, one character in three scenes, quality checklist.
ENTRY = """SAME FACE: paste verbatim; swap only [slots].
FACE LOCK (never reword): Maya, 34, heart-shaped face, wide-set almond hazel eyes, straight dark brows, small straight nose, full lower lip, mole on left cheek, warm-olive skin with pores, black centre-part bob, widow's peak.
STYLE+LIGHT LOCK: editorial photo, 85mm, shallow depth; ivory/terracotta/deep-teal palette; soft warm 3200K key camera-left 45°, cool teal rim right, gentle contrast, fine grain, no plastic skin.
TEMPLATE: [FACE]+[STYLE+LIGHT], [pose=three-quarter, chin level], [wardrobe=cream linen shirt], [camera=eye-level close-up], [scene=ivory studio], half-smile, catchlights.
SCENES: 1 Maya, cream linen, ivory studio, ceramic cup. 2 Same Maya, rust coat, rainy teal street at dusk. 3 Same Maya, black dress, gallery, laughing. Light/palette unchanged.
CHECK (reject if any fails): mole/bob/eye-spacing/brows/nose/lips identical? Key left+warm, rim right+teal? No new colours? Skin textured, hands natural, no extra jewellery/text?"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
