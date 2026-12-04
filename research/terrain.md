# Terrain avoid research

Target: unheadered Japanese FE4 Binary RM 2.97, 4 MiB. Offsets below are file offsets, not SNES bus addresses.

| Terrain | Offset | Expected byte | New byte |
|---|---|---|---|
| Church (教会) | 0x39009 | 0x00 | 0x14 |
| Forest (森) | 0x38FF7 | 0x14 | 0x1E |

User emulator test: church displays 20 and forest displays 30. Earlier forest 0x19 (25) displayed 20; whether actual combat uses 25 remains unknown. Combat forecast, healing and flying-unit behavior still need testing. Offsets are from prior session research; verify against the exact local ROM before writing.
