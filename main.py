import os

ENTRY = """Brown-Butter Vanilla Donuts, Salted Honey Glaze (12)
Dough: 500g bread flour; 240g milk (38C); 60g sugar; 7g instant yeast; 8g salt; 2 eggs (100g); 2 tsp vanilla; 70g butter, browned till nutty, cooled soft; 1L oil.
1. Mix flour, sugar, yeast, salt, milk, eggs, vanilla 2 min. Rest 10 min.
2. Knead 6 min; add butter gradually, knead 4 min till smooth, elastic, slightly tacky (tacky = pillowy; add no flour). Cover, proof 60-75 min at 24-26C till doubled.
3. Roll 12mm thick on floured counter. Cut 8cm rings, 3cm holes; re-roll scraps once. On floured parchment, cover, proof 30-40 min till puffy; fingertip dent springs back slowly.
4. Heat oil 5cm deep to 175C. Fry 2-3 at once, 60-75 sec/side, deep golden; drain on rack. Keep oil 170-180C: cooler = greasy, hotter = raw centre.
Glaze: whisk 200g icing sugar, 45g milk, 30g honey, 15g melted butter, 1 tsp vanilla, pinch salt. Dip warm tops, drip 5 sec, set 10 min. Crisp-edged, cloud-soft; eat within 4 hours."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
