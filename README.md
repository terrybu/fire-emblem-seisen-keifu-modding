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

## Workflow
Keep original ROM and Binary baseline locally. Make incremental patches, check expected bytes before writing, and test each change in a fresh emulator session. Never commit ROMs or save files. No third-party patch redistribution without permission.

## References
- [FE4 Binary documentation](https://serenesforest.net/general/translation-patches-and-hacks/holy-war-rm-aka-binary/)
- [FE4 partial disassembly](https://github.com/ulti-mage/FireEmblem4)

See [terrain research](research/terrain.md) for initial findings.
