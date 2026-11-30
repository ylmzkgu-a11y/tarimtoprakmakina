# Karusel şablonu (@tarimtoprakmakina)

- `build.py`: HTML şablon -> 1080x1350 JPEG (Playwright + /usr/bin/google-chrome).
- Yazı tipleri: Inter / Inter Display (sistemde), IBM Plex Mono (`npm i @fontsource/ibm-plex-mono@5`, build.py ile aynı klasörde node_modules).
- `marka/`: Özgün Tasarım Ofisi logosu, şeffaf siyah ve beyaz.
- `paylasimlar/`: her paylaşımın slayt metinleri ve şemaları.
- Kullanım: build.py, marka/ ve node_modules aynı klasörde olmalı; `python3 paylasimlar/post01_cubix.py <çıktı_klasörü>`.
