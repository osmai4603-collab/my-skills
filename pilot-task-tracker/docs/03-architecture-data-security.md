# Architecture, Data & Security Design — TaskFlow Pilot
**Owner Roles:** `solution-architect`, `data-architect`, `security-engineer`

## 1. القرار المعماري (`ADR-TF-001`)
- فصل واضح بين طبقة العرض (`src/frontend/`), طبقة التطبيق والـ HTTP (`src/backend/handlers.py`), طبقة البيانات (`src/backend/repository.py` + `migrations/001_init.sql`), والأمن (`src/backend/security.py`).
- عدم وجود تبعيات خارجية ثقيلة في التشغيل؛ استخدام Python 3.12 stdlib + SQLite لضمان قابلية التشغيل والتحقق الحتمي.

## 2. نموذج البيانات (`DataArchitectureArtifact`)
- جدول `tasks`:
  - `id INTEGER PRIMARY KEY AUTOINCREMENT`
  - `title TEXT NOT NULL CHECK(length(trim(title)) BETWEEN 1 AND 120)`
  - `status TEXT NOT NULL DEFAULT 'todo' CHECK(status IN ('todo', 'in_progress', 'done'))`
  - `created_at TEXT NOT NULL`, `updated_at TEXT NOT NULL`

## 3. نموذج التهديدات وضوابط الأمن (`STRIDE — Security Engineer`)
- **Spoofing / Elevation:** فرض `hmac.compare_digest` للتحقق من Bearer Token على جميع مسارات `/api/v1/*`.
- **Tampering / Injection:** استعلامات SQL مُعلَّمة (`Parameterized Queries`) فقط؛ التحقق الصارم من JSON schema/types.
- **Information Disclosure:** منع تسريب `stack trace` في ردود `500` وعدم تسجيل التوكن في السجلات.
