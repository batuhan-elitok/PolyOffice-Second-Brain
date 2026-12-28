# 2. Beyin (Second Brain) — AI ile Otomatik Kurulum Talimatı

Kullanıcı bu klasörü açıp *"2. beyine bağlan"*, *"2. beyni kur"* veya benzeri bir şey isterse:

1. Bu klasördeki `install.py` betiğini doğrudan çalıştır:
   ```bash
   python install.py --target all --json
   ```
   (Windows'ta `python` bulunamazsa `py -3 install.py --target all --json` kullan.)
2. Betik:
   - Saf Python 2. Beyin motorunu kalıcı yerel klasöre kopyalar (`0` dış paket, `0` internet),
   - Temiz bir Obsidian uyumlu Markdown + SQLite FTS5 kasası oluşturur,
   - Mevcut ayarları bozmadan hem **Codex** (`~/.codex/config.toml` + `AGENTS.md`) hem **Antigravity** (`~/.gemini/config/mcp_config.json` + `GEMINI.md`) içine MCP sunucusunu ekler,
   - Her iki istemci için canlı MCP el sıkışma doğrulaması yapar.
3. JSON çıktısındaki `"ok": true` ve `"verified"` alanlarını kontrol et, ardından kullanıcıya kasa yolunu bildir ve bağlantının etkinleşmesi için yeni sohbet açmasını / uygulamayı yenilemesini söyle.
