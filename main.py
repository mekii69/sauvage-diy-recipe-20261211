import os

ENTRY_TEXT = (
    "SAUVAGE AT HOME \u2014 inspired-by, not Dior's formula.\n"
    "\n"
    "Top: Calabrian bergamot. Heart: Sichuan pepper, lavender, star anise. "
    "Base: ambroxan, vanilla. Bright citrus-pepper opening, lavender heart, "
    "ambroxan-vanilla drydown.\n"
    "\n"
    "10 mL at 20%. Measure with a 1 mL syringe. Concentrate (2.0 mL; "
    "ambroxan and vanilla as 10% solutions): bergamot FCF 0.7 mL; lavender "
    "0.4 mL; ambroxan 0.5 mL; vanilla absolute 0.2 mL; Sichuan pepper "
    "0.1 mL; star anise 0.1 mL. Pepper/anise stay low: potent.\n"
    "\n"
    "In a dark glass bottle, mix in order: ambroxan, vanilla; lavender, "
    "pepper, star anise; bergamot last. Rest sealed 48 hours, cool and "
    "dark. Add 8.0 mL perfumer's alcohol (95% ethanol); shake, macerate "
    "14 days, shaking daily. Chill 24 hours; filter if cloudy.\n"
    "\n"
    "Safety: patch-test diluted scent on inner forearm; wait 24 hours. "
    "Use bergamot FCF only \u2014 regular bergamot can be phototoxic. Alcohol is "
    "flammable: no flame or smoking, ventilate well. Store sealed, cool, "
    "dark, away from children. Stop if skin irritates."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
