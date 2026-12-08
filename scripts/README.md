# scripts/

Tek seferlik bakım scriptleri. Uygulama bunları çalıştırmaz, deploy etkilenmez.

- `seed/` — veritabanına test/oyun ekleyen scriptler (`seed_*`, `add_*`, `setup_*`)
- `fix/` — mevcut veriyi düzelten/güncelleyen scriptler (`fix_*`, `update_*`, `insert_*`, `delete_*`)
- `debug/` — deneme ve kontrol scriptleri (`test_*`, `check_*`, `get_*`, `scrape_*`)

`from app import ...` kullanan scriptleri proje kökünden modül olarak çalıştır:

```bash
python -m scripts.seed.add_casus_kim
```
