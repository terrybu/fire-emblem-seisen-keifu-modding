# Prologue reinforcements (Binary RM 2.97)

User-tested v0.41: two level-20 Sword Armors (ソードアーマー), both named テリー, iron swords, green allied faction, opening event deployment at (57,12) and (57,14). User reported everything worked in OpenEmu. No independent emulator test by assistant.

## Implementation
- Unheadered file offsets: character records 0x3D7FC and 0x3D86F; IDs B1/B6; class 0x22. These are repurposed IDs, not newly allocated slots. Later-chapter effects of reused records and shared name slot have not been tested.
- Class portrait mapping at 0xB9FF8; character portrait table at 0xB9A88. Generic portrait ID 0xD2.
- Name slot 0xB0 reused; text at 0x39954. May affect other references to the same name.
- Arvis faction AI pointer 0x108295 -> 0xF620; AI table at 0x10F620 retains original group 1, adds group 2 using existing target-all-foes routine at 90:81A6.
- Opening event pointer 0xFE8C2 -> AF:FD8B. Relocated opening script at 0x2FFD8B, retaining shared skipped/unskipped path; original turn-2 pointer at 0xFE8CB remains B1:8344.
- Historical relocated Turn 2 script at 0x30FF16 is no longer referenced, retained for exact reproduction.
- Original player coordinates preserved. Dynamic collision handling, future Arvis arrival, and full campaign regression are not tested.

Source reference: https://github.com/ulti-mage/FireEmblem4 (vanilla disassembly; Binary-specific offsets validated against local ROMs).

No ROM or save files distributed.
