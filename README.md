# 聖戦の系譜 — FE4 Binary Modding

Personal modding research for the original Japanese Fire Emblem: Genealogy of the Holy War, based on FE4 Binary RM 2.97. Preserve Japanese text and existing Binary mechanics.

## Progress
- [x] Apply Binary RM 2.97 to Japanese ROM; boot verified by user in emulator.
- [x] Church (教会) terrain avoid: 0 → 20; forest (森): 20 → 30; both displayed correctly in emulator.
- [ ] Verify actual combat avoid and church healing.
- [ ] Investigate character classes, growths, skills and promotion tables.
- [ ] Investigate existing combat formulas and 65816 assembly.
- [ ] Prototype initiator-only +3 attack, then +10% attack power (先制攻撃補正).
- [ ] Explore sprite recoloring, portraits and custom characters.

## Current release: v0.41 (user-tested in OpenEmu)
- Two level-20 allied ソードアーマー named テリー deploy on Turn 1 at (57,12) and (57,14).
- Generic class portraits, iron swords and Arvis faction AI group 2.
- Lex and Azelle retain their original Turn 2 arrival.
- Build locally: `python tools/build_v041.py path/to/v037.sfc path/to/v041.sfc`.
- See [reinforcement research](research/reinforcements.md).

## Previous release: v0.37
- Custom Arden (アーダン) portrait, corrected zoom and vertical alignment, verified in OpenEmu.
- Two custom mouth animation frames verified in dialogue.
- Battery save migration between versions tested.
- Terrain changes remain intact.
- Promotion-tree extraction is provisional: Arden's General/Shooter menu contradicts the preliminary interpretation.
- Future: reusable portrait importer, save editor, class editor, Lance Master, initiator attack bonus.

## Workflow
Keep original ROM and Binary baseline locally. Make incremental patches, check expected bytes before writing, and test each change in a fresh emulator session. Never commit ROMs or save files. No third-party patch redistribution without permission.

## References
- [FE4 Binary documentation](https://serenesforest.net/general/translation-patches-and-hacks/holy-war-rm-aka-binary/)
- [FE4 partial disassembly](https://github.com/ulti-mage/FireEmblem4)

See [terrain research](research/terrain.md) for initial findings.
