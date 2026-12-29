# PolyOffice Second Brain (Standalone MCP)

[![CI](https://github.com/batuhan-elitok/PolyOffice-Second-Brain/actions/workflows/ci.yml/badge.svg)](https://github.com/batuhan-elitok/PolyOffice-Second-Brain/actions/workflows/ci.yml) [![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](./LICENSE) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)

[🇬🇧 English](#english) · [🇹🇷 Türkçe](#turkce)

---

<a id="english"></a>
## 🇬🇧 English

A local-first, zero-dependency, model-agnostic **Second Brain** exposed over standard stdio **Model Context Protocol (MCP)**. It lets **Codex**, **Google Antigravity**, **Claude Code**, **Cursor**, or any MCP-compatible AI client share the exact same live memory vault concurrently.

- **Zero external `pip` packages:** 100% Python standard library.
- **Obsidian-compatible vault:** Standard Markdown notes with YAML frontmatter, PARA folders (`00_Inbox`, `10_Projects`, `20_Areas`, `30_Resources`, `40_Archives`), and `[[wikilink]]` graph links.
- **Local SQLite FTS5 (BM25):** Fast keyword + 1-hop graph retrieval with zero cloud dependency and zero extra API calls.

> **Looking for the full multi-AI desktop studio?** [**PolyOffice Studio**](https://github.com/batuhan-elitok/PolyOffice-Studio) embeds this exact Second Brain engine alongside **Antigravity, Codex, Claude, Gemini & local Ollama** multi-account failover, **Parallel DAG Multi-Agent Teams**, and a **Universal PC Agent with 1-click Undo** — sharing the same live vault automatically.

---

### Core Features

- **Cross-Tool Live Memory:** Teach a workflow rule, design preference, or architecture decision in one AI tool and every other connected client sees it immediately through concurrent SQLite WAL sync.
- **Token-Efficient Roadmap Retrieval:** Instead of dumping raw chat history into the context window, `brain_roadmap` injects a byte-capped index and only the most relevant active notes.
- **Automatic Distillation (`brain_capture`):** Durable habits, coding standards, UI/aesthetic feedback, and verified architectural choices are saved automatically without repeating *"remember this"* in every chat.
- **Strict Global vs. Project Isolation:** Personal preferences (`scope="global"`) apply across every workspace; project decisions (`scope="project"`) stay locked to their own repository and never leak into unrelated codebases.
- **Flexible Compass, Not a Rigid Rulebook:** Your immediate prompt always overrides saved notes. Saying *"don't use second brain"* bypasses retrieval for that turn; saying *"don't save this"* skips capture.
- **Built-in Privacy & Prompt-Injection Guards:** `data_guard.py` blocks passwords, API keys, private keys, JWTs, and bearer tokens before anything hits disk. Retrieved notes are framed strictly as untrusted reference data.

---

### Effective Multi-Repository Workflow

Second Brain works best when paired with real Git repositories:

- **Consistent global standards across repos:** Store recurring practices once under `scope="global"` (for example: bilingual EN/TR README layout, lightweight GitHub Actions CI per project, branch-and-PR discipline, or UI/code style feedback). Every new repository inherits those standards on turn one without re-explaining them.
- **Isolated per-repo architecture memory:** Store repo-specific invariants under `scope="project"` (target toolchain, test commands, hardware/deployment constraints, module boundaries). Switching from Repo A to Repo B loads only Repo B's decisions plus your global preferences.
- **Lower token usage, fewer regressions:** Agents pull a compact ~1.8 KB roadmap instead of re-reading long instruction walls or making the same review mistake twice.

---

### Custom Slash Commands (`/`) & Portable Skills (`SKILL.md`)

You can pair Second Brain with reusable **Agent Skills** (`SKILL.md`) so short `/` commands trigger repeatable, disciplined workflows across clients (such as `~/.agents/skills/<name>/SKILL.md` in Codex and Antigravity):

| Example Command | Role |
| :--- | :--- |
| `/humanize` | Rewrites drafts or writes new text in natural prose with zero AI cliches. |
| `/humanizeControl` | Scores a draft for robotic AI patterns and pinpoints exact fixes. |
| `/tara` | Read-only codebase/repository structure audit before making changes. |
| `/bug` | Root-cause diagnosis, targeted fix, and verification loop. |
| `/temizle` | Dead-code and unused dependency audit. |
| `/juri` | Rubric-based technical review highlighting concrete gaps. |
| `/konsey` | Multi-perspective design review (architecture, security, UX). |
| `/kisa` | Concise bullet-point output mode (chainable with other commands). |
| `/prompt` | Converts a rough request into a clean, copy-ready prompt without executing tasks. |
| `/git` | Syncs the active repository cleanly with its configured Git remote. |
| `naber` / `hi` | Standalone keyword micro-command: starts a 5-hour AI quota window or reports exact remaining reset time via CLI (`agy usage`) with minimal tokens. |

#### Keyword Micro-Commands (`naber` / `hi` Quota Timer)

Second Brain also supports ultra-lightweight single-word triggers (no `/` required) through tag/slug matching (`retrieve_small_talk_rule`) paired with a starter skill ([`examples/skills/quota-timer/SKILL.md`](./examples/skills/quota-timer/SKILL.md)). For example, sending bare `naber` or `hi`:
- Skips heavy context retrieval and chatty greetings to save tokens.
- Runs the local quota CLI (such as `agy usage`) when available, converts UTC reset timestamps to local time, and immediately reports whether timers are already active plus exact remaining time and percentage.
- Falls back cleanly to a normal conversation whenever an actual task follows the greeting.

#### The `/humanize` (Anti-AI-Slop) Workflow

AI-generated docs, PR descriptions, reports, and messages often share obvious tells: *"It's not just X, it's Y"* negated parallelism, forced groups of three, inflated buzzwords (*delve, tapestry, leverage, game-changer*), robotic transition chains, and filler summaries.

Pairing a **global Second Brain writing guide** with the included starter skill [`examples/skills/humanize/SKILL.md`](./examples/skills/humanize/SKILL.md) fixes this across every tool:
1. Keep your personal writing/tone preferences in a global Second Brain note.
2. Drop `examples/skills/humanize/SKILL.md` into your skills folder (`~/.agents/skills/humanize/SKILL.md`).
3. Prefix any draft or writing request with `/humanize` to get clean, natural English or Turkish output without manual editing.

#### Creating Your Own Skills & `/` Commands

Each custom command is just a small folder containing a single `SKILL.md` file with YAML frontmatter and clear steps (see [`examples/skills/custom-command-template/SKILL.md`](./examples/skills/custom-command-template/SKILL.md)):

```text
~/.agents/skills/
├── humanize/
│   └── SKILL.md
├── quota-timer/
│   └── SKILL.md
└── review-repo/
    └── SKILL.md
```

```markdown
---
name: review-repo
description: "/review-repo — Audit a repository against your saved Second Brain standards."
---

# /review-repo

1. Call `brain_roadmap` with the repo name to load relevant global and project standards.
2. Inspect the repo read-only (README, tests, CI, license, layout).
3. Report concrete gaps grouped by priority with file paths.
```

Best practices for custom skills:
- Keep each `SKILL.md` short and procedural so it stays cheap on context tokens.
- Separate read-only inspection commands (like `/tara`, `/review-repo`) from write/execution commands so shortcuts never grant unintended permissions.
- Put stable personal preferences in **Second Brain** and repeatable step-by-step procedures in **Skills** — together they stay modular and portable across tools.

---

### Installation (3 Ways)

**Requirement:** Python 3.9+ (no `pip install` needed).

#### 1. One-Click Windows Setup
1. Clone or download this repository.
2. Double-click **`KURULUM.bat`**.
3. Restart **Codex** and/or **Antigravity** (or open a new chat).

> `install.py` copies the 4-file pure-Python runtime into a permanent local directory (`%LOCALAPPDATA%\PolyOfficeSecondBrain\runtime` on Windows, `~/.local/share/PolyOfficeSecondBrain/runtime` on macOS/Linux). Deleting the downloaded repo folder afterwards will not break your AI clients.

#### 2. Let Your AI Connect Itself
1. Open this folder in **Codex** or **Antigravity**.
2. Send:
   > *"Run `install.py` in this folder to connect Second Brain to Codex and Antigravity."*
3. The agent reads [`AGENTS.md`](./AGENTS.md), runs `python install.py --target all --json`, verifies live MCP handshakes, and reports the vault path.

#### 3. Command Line (Windows / macOS / Linux)
```bash
# Connect both Codex and Antigravity + run live MCP handshake verification
python install.py --target all

# Connect a single client
python install.py --target codex
python install.py --target antigravity

# Use a custom Obsidian vault directory
python install.py --target all --vault-dir "/path/to/my/second_brain"
```

#### Config Files Managed Safely
The installer merges cleanly without overwriting existing plugins or other MCP servers (creating a `.polyoffice_bak` backup on first edit and validating TOML/JSON before writing):

| AI Client | MCP Config File | Global Rules File |
| :--- | :--- | :--- |
| **Codex** | `~/.codex/config.toml` (`[mcp_servers.polyoffice_brain]`) | `~/.codex/AGENTS.md` |
| **Antigravity** | `~/.gemini/config/mcp_config.json` (`polyoffice-second-brain`) | `~/.gemini/GEMINI.md` |

---

### Exposed MCP Tools

| Tool | Purpose |
| :--- | :--- |
| `brain_roadmap` | Returns a compact, byte-capped roadmap of active preferences and project decisions for the current query. |
| `brain_search` | Searches active, model-visible notes by keyword, tag, or project using local SQLite FTS5 BM25. |
| `brain_read` | Reads the full Markdown body of a specific note by `slug`. |
| `brain_capture` | Distills durable preferences, habits, or architectural decisions from a user message into structured PARA notes. |
| `brain_save` | Explicitly creates or updates a structured Markdown note with title, tags, `use_when`, `scope`, and `[[wikilink]]`s. |

---

### Obsidian Vault & Privacy-Safe Export

Default vault locations:
- **Windows:** `%LOCALAPPDATA%\PolyOfficeSecondBrain\second_brain`
- **macOS / Linux:** `~/.local/share/PolyOfficeSecondBrain/second_brain`

Open this folder in **Obsidian** (*Open folder as vault*) anytime to browse the `[[wikilink]]` graph, edit notes manually, or archive old ones.

To generate a clean, active-only Markdown bundle (excluding `index.sqlite*`, `40_Archives`, and `private`/`archived`/`stale` notes) for backups or remote automations:

```bash
python scripts/export_second_brain.py --export-only
```

This creates `00_Yol_Haritasi.md`, `01_Aktif_Hafiza_Paketi.md`, and `02_Global_Profil_ve_Tercihler.md`.

---

### Running Tests & Clean Uninstall

```bash
# Run unit tests, MCP stdio cross-sync tests, and installer verification
python -m unittest discover -s tests -v

# Disconnect Codex & Antigravity cleanly (never deletes your Markdown notes)
python install.py --uninstall
# Or double-click KALDIR.bat on Windows
```

### License

This repository is licensed under the [GNU General Public License v3.0 (GPL-3.0)](./LICENSE).

---

<a id="turkce"></a>
## 🇹🇷 Türkçe

**Codex**, **Google Antigravity**, **Claude Code**, **Cursor** veya MCP destekleyen herhangi bir yapay zeka istemcisinin aynı canlı hafıza kasasını eşzamanlı olarak paylaşmasını sağlayan, sıfır dış bağımlılıklı ve yerel **2. Beyin (Second Brain)** MCP sunucusu.

- **Sıfır `pip` paketi:** %100 saf Python standart kütüphanesi.
- **Obsidian uyumlu kasa:** YAML frontmatter, PARA klasör yapısı (`00_Inbox`, `10_Projects`, `20_Areas`, `30_Resources`, `40_Archives`) ve `[[wikilink]]` bağlantıları.
- **Yerel SQLite FTS5 (BM25):** İnternet ve ek API maliyeti olmadan hızlı arama ve 1-hop grafik gezintisi.

> **Tam çoklu-AI masaüstü stüdyosunu mu arıyorsun?** [**PolyOffice Studio**](https://github.com/batuhan-elitok/PolyOffice-Studio), bu 2. Beyin motorunu yerleşik olarak içerir; **Antigravity, Codex, Claude, Gemini ve yerel Ollama** çoklu hesap yönetimi, **Paralel DAG Çoklu Ajan Ekipleri** ve **1-tık Geri Al destekli Evrensel PC Ajanı** ile aynı canlı hafıza kasasını doğrudan paylaşır.

---

### Temel Özellikler

- **Araçlar Arası Canlı Hafıza:** Bir yapay zeka aracında öğrettiğin çalışma alışkanlığı, tasarım tercihi veya mimari karar SQLite WAL eşitlemesiyle diğer tüm bağlı araçlarda anında görünür.
- **Az Tokenla Yüksek İsabet (`brain_roadmap`):** Ham sohbet geçmişini bağlama yığmak yerine bayt sınırıyla yalnızca ilgili aktif notların kısa yol haritasını çeker.
- **Otomatik Öğrenme (`brain_capture`):** Her sohbette *"bunu kaydet"* demene gerek kalmadan kalıcı tercihlerini, kodlama standartlarını ve proje kararlarını temiz Markdown notlarına ayıklar.
- **Global ve Proje Kapsamı Ayrımı:** Genel tercihlerin (`scope="global"`) tüm projelerinde geçerli olur; projeye özel teknik kararlar (`scope="project"`) yalnızca o depoda kalır ve başka projelere sızmaz.
- **Katı Kural Listesi Değil, Esnek Pusula:** Anlık isteğin her zaman kayıtlı notlardan önceliklidir. *"2. beyni kullanma"* dediğinde o tur hafıza pas geçilir; *"bunu kaydetme"* dediğinde hiçbir şey yazılmaz.
- **Yerleşik Güvenlik ve Gizlilik:** `data_guard.py` şifre, API anahtarı, özel anahtar, JWT ve token kaydını diske yazılmadan engeller. Geri çağrılan notlar, prompt injection riskine karşı yalnızca referans verisi olarak çerçevelenir.

---

### Repoları ve Çoklu Projeleri Efektif Yönetme

2. Beyin, özellikle birden fazla Git reposuyla çalışırken ciddi zaman ve token tasarrufu sağlar:

- **Tüm repolarda tek tip mühendislik standardı:** İki dilli (EN/TR) README düzeni, her projede hafif GitHub Actions CI, branch → PR → merge alışkanlığı veya UI/kod stili gibi kurallarını `scope="global"` olarak bir kez kaydettiğinde yeni açtığın her repo aynı standartla başlar.
- **Repo bazlı izole mimari hafıza:** Bir projenin derleme komutları, test akışı, hedef donanım/altyapı kısıtları ve modül kararları `scope="project"` altında tutulur. A reposundan B reposuna geçtiğinde yalnızca B'nin kararları ve global tercihlerin yüklenir.
- **Tekrarı ve token israfını azaltma:** Ajanlar her sohbette uzun kural duvarları okumak yerine ~1.8 KB'lık odaklı bir yol haritasıyla doğrudan işe başlar.

---

### Özel `/` Komutları ve Taşınabilir Skill'ler (`SKILL.md`)

2. Beyin'i yerel **Agent Skill** (`SKILL.md`) dosyalarıyla birlikte kullandığında tek kelimelik `/` kısayollarıyla tutarlı iş akışları çalıştırabilirsin (`~/.agents/skills/<komut>/SKILL.md`):

| Örnek Komut | Görevi |
| :--- | :--- |
| `/humanize` | Hazır metni insan diline çevirir veya istenen metni yapay zeka kalıpları olmadan baştan yazar. |
| `/humanizeControl` | Bir metindeki yapay/robotik yerleri tespit edip puanlar ve somut düzeltme önerir. |
| `/tara` | Değişiklik yapmadan proje yapısını salt okunur inceler. |
| `/bug` | Hatanın kök nedenini bulur, hedefli düzeltme yapar ve doğrular. |
| `/temizle` | Kullanılmayan kod ve bağımlılıkları raporlar. |
| `/juri` | Projeyi belirli kriterlerle puanlayıp eksikleri önceliklendirir. |
| `/konsey` | Konuyu farklı uzman bakış açılarıyla (mimari, güvenlik, UX) değerlendirir. |
| `/kisa` | Kısa ve doğrudan maddeli yanıt verir (diğer komutlarla zincirlenebilir). |
| `/prompt` | İsteği yürütmeden kopyalanabilir temiz bir prompt taslağına çevirir. |
| `/git` | Aktif repoyu bağlı Git uzak deposuyla temiz şekilde eşitler. |
| `naber` / `hi` | Tek kelimelik mikro komut: 5 saatlik AI kota sayacını minimum tokenla başlatır veya aktifse CLI (`agy usage`) üzerinden yenilenmeye kalan süreyi ve yüzdeyi anında bildirir. |

#### Anahtar Kelime Mikro Komutları (`naber` / `hi` Kota Sayacı)

2. Beyin, `/` işareti gerektirmeyen tek kelimelik özel kısayolları etiket/slug eşleşmesiyle (`retrieve_small_talk_rule`) doğal olarak destekler ([`examples/skills/quota-timer/SKILL.md`](./examples/skills/quota-timer/SKILL.md)). Örneğin tek başına `naber` veya `hi` gönderildiğinde:
- Gereksiz bağlam çekimi ve uzun sohbet yanıtı atlanarak token tasarrufu sağlanır.
- Ortamda canlı kota komutu (`agy usage` vb.) varsa UTC yenilenme saatini yerel saate çevirip sayaçların aktif olup olmadığını, kalan süreyi ve kalan yüzdeyi doğrudan yazar.
- Mesajın yanında gerçek bir soru/görev varsa normal sohbet akışına geçer.

#### `/humanize` (Doğal Yazım / Anti-AI Slop) Akışı

Yapay zeka çıktılarında sık tekrarlanan belirgin kalıplar vardır: *"Sadece X değil, aynı zamanda Y"* negatif paralelliği, zoraki üçlü gruplama, şişirme kelimeler (*çığır açan, ezber bozan, dönüm noktası, bütünsel, sinerji*), çeviri kokan girişler (*"Günümüzün hızla değişen dünyasında..."*) ve peş peşe dizilen robotik bağlaçlar.

Global bir **yazım/üslup 2. Beyin notu** ile repodaki [`examples/skills/humanize/SKILL.md`](./examples/skills/humanize/SKILL.md) şablonunu birleştirdiğinde:
1. Kendi üslup ve yazım tercihlerini 2. Beyin'de tek bir global notta tutarsın.
2. `examples/skills/humanize/SKILL.md` dosyasını `~/.agents/skills/humanize/SKILL.md` yoluna kopyalarsın.
3. Herhangi bir rapor, README, e-posta, PR açıklaması veya duyuru üretirken başına `/humanize` yazarak doğal ve net Türkçe/İngilizce metin alırsın.

#### Kendi Skill'ini ve `/` Komutunu Oluşturma

Her özel komut, içinde YAML üst bilgisi ve net adımlar bulunan tek bir `SKILL.md` dosyasından oluşur (başlangıç şablonu: [`examples/skills/custom-command-template/SKILL.md`](./examples/skills/custom-command-template/SKILL.md)):

```text
~/.agents/skills/
├── humanize/
│   └── SKILL.md
├── quota-timer/
│   └── SKILL.md
└── review-repo/
    └── SKILL.md
```

```markdown
---
name: review-repo
description: "/review-repo — Aktif repoyu 2. Beyin standartlarına göre salt okunur denetle."
---

# /review-repo

1. `brain_roadmap` ile ilgili global ve proje standartlarını çek.
2. Repoyu salt okunur incele (README, testler, CI, lisans, klasör düzeni).
3. Somut eksikleri dosya yollarıyla birlikte öncelik sırasına göre listele.
```

Skill yazarken dikkat edilecek 3 nokta:
- `SKILL.md` dosyalarını kısa ve adım odaklı tut; çağrıldığında gereksiz token harcamasın.
- Salt okunur inceleme komutlarını (`/tara`, `/review-repo`) dosya değiştiren komutlardan ayır; kısayol ek yetki üretmesin.
- Kalıcı kişisel tercihlerini **2. Beyin'de**, tekrarlayan adım dizilerini ise **Skill'lerde** tut; bu ayrım tüm araçlar arasında temiz taşınabilirlik sağlar.

---

### Kurulum (3 Yöntem)

**Gereksinim:** Python 3.9+ (`pip install` gerekmez).

#### 1. Windows'ta Tek Tık Kurulum
1. Bu repoyu indir veya `git clone` ile çek.
2. **`KURULUM.bat`** dosyasına çift tıkla.
3. **Codex** ve/veya **Antigravity**'yi yeniden başlat (veya yeni sohbet aç).

> `install.py` 4 dosyalık saf Python motorunu kalıcı yerel klasöre (`%LOCALAPPDATA%\PolyOfficeSecondBrain\runtime`) kopyalar. İndirdiğin klasörü sonradan silsen bile bağlantın çalışmaya devam eder.

#### 2. Doğrudan Yapay Zekaya Kurdur
1. Bu klasörü **Codex** veya **Antigravity** içinde aç.
2. Şu mesajı gönder:
   > *"Bu klasördeki `install.py` betiğini çalıştırıp 2. Beyin'i Codex ve Antigravity'ye bağla."*
3. Ajan [`AGENTS.md`](./AGENTS.md) dosyasını okuyup `python install.py --target all --json` komutunu çalıştırır ve canlı MCP el sıkışma testini doğrular.

#### 3. Terminalden Kurulum (Windows / macOS / Linux)
```bash
# Hem Codex hem Antigravity bağlantısı + canlı MCP testi
python install.py --target all

# Tek bir istemci için
python install.py --target codex
python install.py --target antigravity

# Özel bir Obsidian kasa klasörü ile
python install.py --target all --vault-dir "C:\Yol\second_brain"
```

> Kurulum mevcut `config.toml` ve `mcp_config.json` ayarlarını bozmadan sadece kendi bloğunu ekler, ilk düzenlemede `.polyoffice_bak` yedeği alır ve TOML/JSON doğrulamasından sonra yazar.

---

### Obsidian Kasası, Dışa Aktarım ve Testler

Varsayılan kasa klasörü (`%LOCALAPPDATA%\PolyOfficeSecondBrain\second_brain` veya `~/.local/share/PolyOfficeSecondBrain/second_brain`) doğrudan **Obsidian** ile (*Open folder as vault*) açılıp grafik görünümde incelenebilir.

Arşivleri, özel notları ve SQLite dosyalarını hariç tutarak yalnızca aktif Markdown paketini dışa aktarmak için:

```bash
python scripts/export_second_brain.py --export-only
```

Testleri çalıştırmak ve bağlantıyı notlarına dokunmadan kaldırmak için:

```bash
# Birim testleri + canlı MCP stdio ve kurulum testleri
python -m unittest discover -s tests -v

# Bağlantıları temiz kaldır (Markdown notların silinmez)
python install.py --uninstall
# Windows'ta KALDIR.bat dosyasına çift tıklayabilirsin
```

### Lisans

Bu depo [GNU Genel Kamu Lisansı v3.0 (GPL-3.0)](./LICENSE) ile lisanslanmıştır.
