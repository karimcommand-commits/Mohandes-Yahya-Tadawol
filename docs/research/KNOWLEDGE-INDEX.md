# فهرس المعرفة — مهندس يحيى للتداول

> يُولّد هذا الملف آلياً من ملفات Markdown الموجودة في المستودع. هو فهرس بنيوي للمسارات والعناوين وبصمات المحتوى، وليس حكماً على صحة المعلومات أو صلاحيتها التداولية.

- عدد الملفات المفهرسة: **90**
- آلية التحديث: GitHub Actions عند تغيّر ملفات المعرفة، ومرة يومياً.
- مصدر الحقيقة: الملفات الأصلية؛ هذا الفهرس لا يستبدلها.

## الملفات

### [docs/exchange/BINANCE-PLATFORM-GUIDE.md](../../docs/exchange/BINANCE-PLATFORM-GUIDE.md)

- SHA-256: af759d65aecbdfed93309c7dd2ab7ff6c873532205a9e5b67668fe1434063aa7
- العناوين:
  - # دليل منصة Binance — الفهم التشغيلي والرسوم والإيداع والسحب
  - ## 1. ما هي Binance؟
  - ## 2. ما الذي قد تدفعه؟
  - ### أ. عمولة التداول الفوري Spot
  - ### ب. التحويل Convert
  - ### ج. الإيداع والسحب
  - ## 3. كيف يدخل المال إلى Binance؟
  - ### المسار الأول: تحويل بنكي باليورو (SEPA)
  - ### المسار الثاني: بطاقة بنكية
  - ### المسار الثالث: شراء P2P
  - ### المسار الرابع: إيداع عملة رقمية من محفظة أو منصة أخرى
  - ## 4. كيف تخرج الأموال من Binance؟
  - ### أ. سحب اليورو إلى البنك
  - ### ب. سحب العملات الرقمية إلى محفظة خارجية
  - ## 5. ما الفرق بين أرصدة المحافظ داخل Binance؟
  - ## 6. مخاطر يجب فهمها
  - ## 7. حدود مشروع Yahya AI Trading Lab
  - ## 8. قائمة التحقق قبل أي عملية مالية
  - ## 9. المصادر الرسمية

### [docs/MARD_AGENT_MEMORY.md](../../docs/MARD_AGENT_MEMORY.md)

- SHA-256: 2d8acef83bd67f52dfcb738d4b6ec5630e506c2944d9135bfa904da0d9af8024
- العناوين:
  - # Mard / Trading Agent Memory Bridge
  - ## Canonical source
  - ## Identity and separation
  - ## YATL purpose and architecture
  - ## Non-negotiable safety boundaries
  - ## Research and decision discipline
  - ## Repository status recorded in canonical documents
  - ## Required behavior when answering trading questions
  - ## Canonical documents inspected
  - ## Provenance at bridge creation

### [docs/MASTER-PLAN.md](../../docs/MASTER-PLAN.md)

- SHA-256: f934b40c4b693ed421d4fccb66d44e41e1e3dff8de041e7f66a4e753df9d2e40
- العناوين:
  - # YATL — نقشه مرجع اجرا و وضعیت پروژه
  - ## منشأ و حدود سند
  - ## تعریف پروژه و پایان آن
  - ## اصل حاکم اقتصادی — Profitability over Complexity
  - ## الحاقیه رسمی 2026-10-21 — کشف و آزمون مقیاس‌پذیر تا میلیون‌ها ایده
  - ### موجودی واقعی و منشأ فرضیه‌ها (baseline معتبر در 2026-10-21)
  - ### برنامه رسمی مقیاس میلیونی (AF-DISCOVERY-SCALE)
  - ### وابستگی‌های اجرایی فوری
  - ## ترتیب ثابت فازها
  - ## وضعیت authoritative فعلی — 2026-09-22
  - ## مسیر تحقیقاتی موازی — Crisis & Regime Stress Lab — شروع 2026-09-23
  - ### ساختار رسمی Research Track
  - ### قانون جداسازی از P10
  - ### فاز اول — Research و Data Acquisition
  - ### Crisis Museum اولیه
  - ### دو نوع آزمون
  - ### خروجی اجباری هر Crisis Run
  - ### اصل Survival before Profit
  - ### Backlog پژوهشی وابسته به evidence
  - ### طراحی پژوهش تکمیلی و Anti-Overfitting Rules
  - #### Control Windows
  - ##### گزارش پیوسته چندساله — Continuous Long-Horizon Replay
  - #### Baseline comparison
  - #### Shock Severity Model
  - #### Random Stress / Random Historical Windows
  - #### Market Shock Detector — research gate before implementation
  - #### News / Macro / AI deferral
  - #### Historical Strategy Lab — Historical Mastery + Forward Validation
  - ##### Market Regime Library
  - ##### Walk-forward discipline

### [docs/OPEN-SOURCE-DESIGN-REFERENCES.md](../../docs/OPEN-SOURCE-DESIGN-REFERENCES.md)

- SHA-256: 4554fbdab80cc5a6f15bc701cf3a0c982d4116d74c5291c5a22593b512661ef7
- العناوين:
  - # External open-source design references
  - ## Source files reviewed
  - ## Non-adoption rule

### [docs/P1-IMPLEMENTATION-PLAN.md](../../docs/P1-IMPLEMENTATION-PLAN.md)

- SHA-256: a8fccb1ebb58f5dc389b3c99d9d35bb5054fc2a42617b77a0f01bf0087ff2229
- العناوين:
  - # P1 — Market Data Layer implementation plan
  - ## Fixed scope and policy
  - ## Delivery sequence
  - ### P1-001 — Candle contract and configuration
  - ### P1-002 — Public Binance REST client
  - ### P1-003 — Paginated historical OHLCV downloader
  - ### P1-004 — Normalization and candle state
  - ### P1-005 — SQLite storage and migrations
  - ### P1-006 — Duplicate and missing-candle detection
  - ### P1-007 — WebSocket market stream
  - ### P1-008 — Data health report
  - ### P1-009 — BTCUSDT and ETHUSDT datasets
  - ### P1-010 — P1 final audit and checkpoint
  - ## Intended module boundaries

### [docs/P10-IMPLEMENTATION-PLAN.md](../../docs/P10-IMPLEMENTATION-PLAN.md)

- SHA-256: 2fcc58e3d57fe3bbcf37f80dd90b39377697cd55d3796de7044cee2daf1dd358
- العناوين:
  - # P10 — Forward / Paper Validation implementation plan
  - ## Purpose
  - ## Economic doctrine
  - ## Non-negotiable boundaries
  - ## Fixed delivery sequence
  - ### P10-001 — Validation policy and immutable preregistration contracts
  - ### P10-002 — Candidate freeze and pre-registered economic gates
  - ### P10-003 — New-data window seal and no-peek boundary
  - ### P10-004 — Read-only forward market-data ingestion and quality gate
  - ### P10-005 — Frozen baseline forward Paper runner
  - ### P10-006 — Cost- and risk-aware forward economics
  - ### P10-007 — Consistency, regime stability and failure/recovery gate
  - ### P10-008 — Guarded validation export and CLI
  - ### P10-009 — Adversarial forward-validation matrix
  - ### P10-010 — Independent final economic audit
  - ## Phase transition
  - ## P10-010 final acceptance evidence
  - ## Operational collector and monitoring continuation — 2026-09-22
  - ## P10 operational monitoring acceptance — 2026-09-22

### [docs/P10-MONITORING.md](../../docs/P10-MONITORING.md)

- SHA-256: 35495051dab1f27e05a1b9dddff7d043cfcc288b5496390d78c75db18b024461
- العناوين:
  - # P10 Operations Monitoring — Dashboard + Telegram
  - ## Runtime layout
  - ## 1. Create monitor-owned directories
  - ## 2. Install dashboard units
  - ## 3. Configure Telegram credentials
  - ## 4. Install Telegram monitoring units
  - ## Operational behavior
  - ## Checks
  - ## Disable monitoring without touching collection
  - ## Acceptance evidence

### [docs/P10-OPERATIONS.md](../../docs/P10-OPERATIONS.md)

- SHA-256: 91d825971707a7a435c4956978c79b48541d8467e826021450ba28c9b35a8c05
- العناوين:
  - # P10 Operations — Real Forward Collection on VPS
  - ## Frozen chronology
  - ## VPS paths
  - ## One-shot collector command
  - ## systemd installation
  - ## Validation status
  - ## First real forward runtime evidence
  - ## Operational invariants
  - ## Optional operator monitoring

### [docs/P2-IMPLEMENTATION-PLAN.md](../../docs/P2-IMPLEMENTATION-PLAN.md)

- SHA-256: bcfd706fa680d42378aa62d8eb51259db26418d4e6c420623e49df8d640601c8
- العناوين:
  - # P2 — Backtesting Engine implementation plan
  - ## Fixed scope and simulation law
  - ## Delivery sequence
  - ### P2-001 — Point-in-time contract and policy
  - ### P2-002 — Accepted dataset loader
  - ### P2-003 — Deterministic event clock
  - ### P2-004 — Paper intent and fill model
  - ### P2-005 — Fees, slippage and precision
  - ### P2-006 — Portfolio ledger and invariants
  - ### P2-007 — Performance metrics
  - ### P2-008 — Reproducible artifacts
  - ### P2-009 — Real-data scripted runtime scenarios
  - ### P2-010 — P2 final audit and checkpoint
  - ## Intended module boundaries

### [docs/P3-IMPLEMENTATION-PLAN.md](../../docs/P3-IMPLEMENTATION-PLAN.md)

- SHA-256: ef41ead5775e4b1e225c7423089abf886885f3537cd3a91528fe69b9be2752b5
- العناوين:
  - # P3 — Strategy Framework implementation plan
  - ## Fixed boundaries
  - ## Delivery sequence
  - ### P3-001 — Signal contract and safety boundary
  - ### P3-002 — Point-in-time feature primitives
  - ### P3-003 — Higher-timeframe regime classifier
  - ### P3-004 — Strategy registry and frozen configuration
  - ### P3-005 — Trend-pullback candidate v1
  - ### P3-006 — Breakout candidate v1
  - ### P3-007 — Signal lifecycle and P2 research adapter
  - ### P3-008 — Evaluation protocol and anti-overfitting gates
  - ### P3-009 — Accepted-data candidate runs
  - ### P3-010 — P3 final audit and checkpoint
  - ## Intended module boundaries

### [docs/P4-IMPLEMENTATION-PLAN.md](../../docs/P4-IMPLEMENTATION-PLAN.md)

- SHA-256: e96a80e553203b64a06953835bb7fdb5403b596447d766325d6a2338a826d764
- العناوين:
  - # P4 — Risk Manager implementation plan
  - ## Fixed boundaries
  - ## Frozen initial policy `P4_RISK_V1`
  - ## Delivery sequence
  - ### P4-001 — Risk contracts and safety boundary
  - ### P4-002 — Exact loss-budget position sizing
  - ### P4-003 — Cash, notional and exposure limits
  - ### P4-004 — Point-in-time portfolio/session state
  - ### P4-005 — Protective-level and cost-aware gate
  - ### P4-006 — Loss and drawdown circuit breakers
  - ### P4-007 — Kill Switch state machine
  - ### P4-008 — P3-to-P2 risk adapter
  - ### P4-009 — Deterministic adversarial scenario matrix
  - ### P4-010 — P4 final audit and checkpoint
  - ## Intended module boundaries

### [docs/P5-IMPLEMENTATION-PLAN.md](../../docs/P5-IMPLEMENTATION-PLAN.md)

- SHA-256: 1ff8665cd9619024283f1237ce2ea6943cb0e0f72811aa234fcdd420d919cab3
- العناوين:
  - # P5 — Local Paper execution, reconciliation and recovery plan
  - ## Fixed boundaries
  - ## Delivery sequence
  - ### P5-001 — Local Paper contracts and recovery boundary
  - ### P5-002 — Transactional intent journal and idempotency
  - ### P5-003 — Local Paper order state machine
  - ### P5-004 — Accepted P2 fill and cost integration
  - ### P5-005 — Atomic fill and portfolio projection
  - ### P5-006 — Startup reconciliation
  - ### P5-007 — Snapshot and fail-closed recovery
  - ### P5-008 — Guarded local runner and operator CLI
  - ### P5-009 — Deterministic adversarial execution matrix
  - ### P5-010 — Independent final audit and checkpoint
  - ## Intended module boundaries
  - ## Runtime evidence policy
  - ## External design inputs
  - ## Phase closeout — 2026-09-19

### [docs/P6-IMPLEMENTATION-PLAN.md](../../docs/P6-IMPLEMENTATION-PLAN.md)

- SHA-256: b8175429a9a82fde40183679c3d2d9e821e70e22ca00a1f101168b633feb3ba5
- العناوين:
  - # P6 — AI Analyst implementation plan
  - ## Purpose
  - ## Non-negotiable boundaries
  - ## Delivery sequence
  - ### P6-001 — Analyst policy and immutable contracts
  - ### P6-002 — Point-in-time evidence bundle
  - ### P6-003 — Deterministic analyst baseline
  - ### P6-004 — Model request boundary
  - ### P6-005 — Strict model-response schema
  - ### P6-006 — Claim/evidence grounding gate
  - ### P6-007 — Analyst journal and reproducible trace
  - ### P6-008 — Guarded analyst CLI
  - ### P6-009 — Adversarial analyst matrix
  - ### P6-010 — Independent final audit
  - ## Exit condition

### [docs/P7-IMPLEMENTATION-PLAN.md](../../docs/P7-IMPLEMENTATION-PLAN.md)

- SHA-256: 80bda8998c4ae6727d2cd110eba4ee82de26eed34f8f71931941aa327e8f5410
- العناوين:
  - # P7 — Journal / Analytics implementation plan
  - ## Purpose
  - ## Non-negotiable boundaries
  - ## Delivery sequence
  - ### P7-001 — Analytics policy and immutable contracts
  - ### P7-002 — Read-only upstream ingestion manifest
  - ### P7-003 — Unified point-in-time timeline
  - ### P7-004 — Completed Paper trade reconstruction
  - ### P7-005 — Deterministic performance metrics
  - ### P7-006 — Strategy / evidence segmentation
  - ### P7-007 — Reconciliation and analytics-quality gate
  - ### P7-008 — Guarded analytics export and CLI
  - ### P7-009 — Adversarial analytics matrix
  - ### P7-010 — Independent final audit
  - ## Exit condition
  - ## Closure

### [docs/P8-IMPLEMENTATION-PLAN.md](../../docs/P8-IMPLEMENTATION-PLAN.md)

- SHA-256: 85919353c1531a7818e55b04ded314ccfc14ac961cf4ce5b29f5f6067d2d4123
- العناوين:
  - # P8 — Dashboard implementation plan
  - ## Purpose
  - ## Non-negotiable boundaries
  - ## Delivery sequence
  - ### P8-001 — Dashboard policy and immutable view contracts
  - ### P8-002 — Accepted P7 export loader and provenance binding
  - ### P8-003 — System / safety / quality overview projection
  - ### P8-004 — Completed-trade table projection
  - ### P8-005 — Performance and segmentation views
  - ### P8-006 — Quality and diagnostic view
  - ### P8-007 — Deterministic self-contained local dashboard renderer
  - ### P8-008 — Guarded dashboard CLI and atomic publication
  - ### P8-009 — Adversarial dashboard matrix
  - ### P8-010 — Independent final audit
  - ## Exit condition
  - ## Closure

### [docs/P9-IMPLEMENTATION-PLAN.md](../../docs/P9-IMPLEMENTATION-PLAN.md)

- SHA-256: a9eb267f89c82e48cf19af306bdbc35136e6ebc234ab3fd72352220b26075f9d
- العناوين:
  - # P9 — Telegram notification implementation plan
  - ## Purpose
  - ## Non-negotiable boundaries
  - ## Delivery sequence
  - ### P9-001 — Notification policy and immutable contracts
  - ### P9-002 — Accepted upstream projection and deterministic formatter
  - ### P9-003 — Outbound-only Telegram transport
  - ### P9-004 — Delivery guard, deduplication and bounded retry
  - ### P9-005 — Guarded notifier runner and adversarial notification matrix
  - ### P9-006 — Independent final audit
  - ## AI direction after the baseline
  - ## Economic gate preserved
  - ## Exit condition

### [docs/research/AI-INDEXING-POLICY.md](../../docs/research/AI-INDEXING-POLICY.md)

- SHA-256: aec6e863953f69efca7fda21ffffc912a42cf78c6b29b86952e1aa07fdf9a90a
- العناوين:
  - # سياسة الفهرسة والمراجعة الدورية للمعرفة
  - ## الهدف
  - ## النطاق
  - ## دورة الفهرسة الآلية الحالية
  - ## واجب المراجعة الذكية الدلالية
  - ## شرط التشغيل

### [docs/research/alpha-factory/AF-01A-OPPORTUNITY-DATA-POLICY-v1.0.md](../../docs/research/alpha-factory/AF-01A-OPPORTUNITY-DATA-POLICY-v1.0.md)

- SHA-256: ac061d24af0c45d88bff70c3f5b4d3db0f4eb6502b1b250def97e89f669b87c9
- العناوين:
  - # YATL Alpha Factory — AF-01A Opportunity Data Policy v1.0
  - ## 1. Two-dimensional universe
  - ## 2. Canonical reference lane
  - ## 3. Primary discovery venue
  - ## 4. Point-in-time asset eligibility
  - ## 5. Survivorship controls
  - ## 6. Liquidity and opportunity layers
  - ## 7. Timeframes
  - ## 8. Venue-context lane
  - ## 9. Quote-asset dependency
  - ## 10. Gap and missing-data policy
  - ## 11. Provenance and immutability
  - ## 12. Evidence partitions
  - ## 13. Data dependency declaration
  - ## 14. Early capacity metadata
  - ## 15. Universe-selection blind spots
  - ## 16. AF-01A decisions vs AF-01B implementation
  - ## 17. Exit condition for AF-01A

### [docs/research/alpha-factory/AF-01B-IMPLEMENTATION-CLOSEOUT-v1.0.md](../../docs/research/alpha-factory/AF-01B-IMPLEMENTATION-CLOSEOUT-v1.0.md)

- SHA-256: aa1956bd8c770a8efb4af0029520149823fa5f7f1781e3f7d54d595b96051abd
- العناوين:
  - # AF-01B Opportunity Data Foundation — Implementation Closeout v1.0
  - ## Implemented
  - ## Director hardening before merge
  - ## Bounded validation
  - ## Evidence boundary
  - ## Interpretation

### [docs/research/alpha-factory/AF-01B-OPPORTUNITY-DATA-IMPLEMENTATION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/AF-01B-OPPORTUNITY-DATA-IMPLEMENTATION-CONTRACT-v1.0.md)

- SHA-256: 6f35932c8f006805b5e6b181aada1792e387ff639e6131e814e8838c08098b91
- العناوين:
  - # YATL AF-01B — Opportunity Data Foundation Implementation Contract v1.0
  - ## 1. Purpose
  - ## 2. Scope boundary
  - ## 3. Primary research venue
  - ## 4. Universe lifecycle record
  - ## 5. Product exclusions
  - ## 6. Point-in-time eligibility API
  - ## 7. Universe policy separation
  - ## 8. Liquidity metadata
  - ## 9. Base data and derived views
  - ## 10. Gap-aware policy
  - ## 11. Provenance
  - ## 12. Existing CRL compatibility
  - ## 13. Candidate data dependency API
  - ## 14. Development evidence isolation
  - ## 15. Storage layout
  - ## 16. Universe index
  - ## 17. Historical delisting/survivorship
  - ## 18. Symbol changes / rebrands
  - ## 19. Initial bounded implementation validation
  - ## 20. Bulk population gate
  - ## 21. Tests
  - ### Lifecycle
  - ### Eligibility
  - ### Canonical data
  - ### Derived views
  - ### Liquidity
  - ### Safety
  - ## 22. CI acceptance
  - ## 23. Implementation package

### [docs/research/alpha-factory/AF-01C-ARCHIVE-ADAPTER-IMPLEMENTATION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/AF-01C-ARCHIVE-ADAPTER-IMPLEMENTATION-CONTRACT-v1.0.md)

- SHA-256: 1274c0b5436e53e3a76216f57463004976a63642bdad82679fdef11006f7bd4a
- العناوين:
  - # AF-01C — Historical Archive Inventory & Bulk Adapter Implementation Contract v1.0
  - ## 1. Goal
  - ## 2. Source boundary
  - ## 3. Inventory discovery
  - ## 4. Inventory filter for MCF-PROD-001
  - ## 5. Generalized archive planner
  - ## 6. Archive policy
  - ## 7. Recovery/fallback classifications
  - ## 8. Object ledger
  - ## 9. Symbol/lifecycle build
  - ## 10. Product classification
  - ## 11. Bounded pilot only during Work
  - ## 12. Runtime / storage
  - ## 13. CLI
  - ## 14. Tests
  - ## 15. CI
  - ## 16. Work output

### [docs/research/alpha-factory/AF-01C-BULK-POPULATION-PLAN-v1.0.md](../../docs/research/alpha-factory/AF-01C-BULK-POPULATION-PLAN-v1.0.md)

- SHA-256: 625382fcd8ce5168ff7e2ce7e9217b07be3b77a03a768fb9a62a56076404b464
- العناوين:
  - # AF-01C — Bulk Opportunity-Data Population Plan v1.0
  - ## 1. Objective
  - ## 2. Public source lane
  - ## 3. Historical symbol inventory rule
  - ## 4. Development time boundary
  - ## 5. Base interval
  - ## 6. Candidate archive objects
  - ## 7. Product classification
  - ## 8. Archive integrity policy
  - ## 9. Historical archive anomaly policy
  - ## 10. Lifecycle inference
  - ## 11. Population phases
  - ### P-A Inventory
  - ### P-B Pilot
  - ### P-C Broad population
  - ### P-D Derived views
  - ### P-E Index / liquidity
  - ### P-F Freeze
  - ## 12. Restart / resume
  - ## 13. Runtime location
  - ## 14. Bulk population completion gate
  - ## 15. No strategy outcomes

### [docs/research/alpha-factory/AF-01C-HISTORICAL-UNIVERSE-CLOSEOUT-v1.0.md](../../docs/research/alpha-factory/AF-01C-HISTORICAL-UNIVERSE-CLOSEOUT-v1.0.md)

- SHA-256: 8b30ba21bf74cccbab22d0e3991d4f1ee3c639c22a4f7362a77652f79c35a0d3
- العناوين:
  - # AF-01C — Historical Universe Acquisition Closeout v1.0
  - ## Accepted repository state
  - ## Population gate
  - ## Reconciliation gate
  - ## Benchmark evidence
  - ## Evidence boundary
  - ## Next gate

### [docs/research/alpha-factory/AF-01C-PC-BROAD-POPULATION-EXECUTION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/AF-01C-PC-BROAD-POPULATION-EXECUTION-CONTRACT-v1.0.md)

- SHA-256: dafa7bd2a0f08490b11d4efefd045c5f02f5857da5114b0454809624e97622da
- العناوين:
  - # AF-01C P-C — Broad Population Execution Contract v1.0
  - ## 1. Objective
  - ## 2. Frozen upstream evidence
  - ## 3. P-C frozen cardinality
  - ## 4. Planner scalability gate
  - ## 5. Runtime isolation
  - ## 6. Storage preflight
  - ## 7. Broad plan
  - ## 8. Acquisition policy
  - ## 9. Restart / resume
  - ## 10. Batching
  - ## 11. Population status
  - ## 12. Reconciliation
  - ## 13. Product classification
  - ## 14. Implementation scope
  - ## 15. Acceptance before broad continuation
  - ## 16. Git / merge policy

### [docs/research/alpha-factory/AF-01C-PC-FAST-BENCHMARK-1200.md](../../docs/research/alpha-factory/AF-01C-PC-FAST-BENCHMARK-1200.md)

- SHA-256: 14a0cbfefba2af5e9720f8ae8a1b0924df6995e62e8ede67450754480152d089
- العناوين:
  - # AF-01C P-C — Fast-Path Benchmark Evidence at 1,200 Identities
  - ## Preconditions
  - ## Benchmark configuration
  - ## Result
  - ## Interpretation

### [docs/research/alpha-factory/AF-01C-PC-FINAL-RECONCILIATION-EVIDENCE-v1.0.md](../../docs/research/alpha-factory/AF-01C-PC-FINAL-RECONCILIATION-EVIDENCE-v1.0.md)

- SHA-256: b28589f1ce1cd3b18f7f4df5c7ca3ce741b93521963b46a7766b6447d51cc03d
- العناوين:
  - # AF-01C P-C — Final Population and Reconciliation Evidence
  - ## Executable code
  - ## Frozen population result
  - ## Final reconciliation
  - ## Reconciliation performance defect and correction
  - ## Governance
  - ## VPS report package

### [docs/research/alpha-factory/AF-01C-PC-THROUGHPUT-OPTIMIZATION-v1.0.md](../../docs/research/alpha-factory/AF-01C-PC-THROUGHPUT-OPTIMIZATION-v1.0.md)

- SHA-256: d09615d28a4df4db459d80abd0cf72668bdc0422c4ff28b5a1f3f08fab25fc66
- العناوين:
  - # AF-01C P-C — Throughput Optimization v1.0
  - ## Objective
  - ## Non-negotiable invariants
  - ## Identified bottlenecks
  - ## Fast-path design
  - ## Fail-closed behavior
  - ## Benchmark gate

### [docs/research/alpha-factory/AF-02A-CANDIDATE-REGISTRY-V2-SCHEMA-v1.0.md](../../docs/research/alpha-factory/AF-02A-CANDIDATE-REGISTRY-V2-SCHEMA-v1.0.md)

- SHA-256: 8ac5fe1863de43bb9477023009d666e33d901df6608d7e9befdf74c0b44de269
- العناوين:
  - # YATL Alpha Factory — AF-02A Candidate Registry v2 Schema v1.0
  - ## 1. Design principles
  - ## 2. Identity
  - ## 3. Source layer
  - ## 4. Source-to-YATL adaptation layer
  - ## 5. Lifecycle state
  - ## 6. Economic taxonomy
  - ## 7. Market and data scope
  - ## 8. Opportunity and trading-profile metadata
  - ## 9. Regime and conditional-edge fields
  - ## 10. Trial and multiple-testing accounting
  - ## 11. Evidence ledger
  - ## 12. Failure and salvage ledger
  - ## 13. Benchmark and attribution metadata
  - ## 14. Capacity and venue dependence
  - ## 15. Strategy-decay lifecycle
  - ## 16. Authorization fields
  - ## 17. Immutability and mutation rules
  - ## 18. Migration policy
  - ## 19. Required registry queries
  - ## 20. AF-02A exit gate

### [docs/research/alpha-factory/AF-02B-REGISTRY-V2-MIGRATION-CLOSEOUT-v1.0.md](../../docs/research/alpha-factory/AF-02B-REGISTRY-V2-MIGRATION-CLOSEOUT-v1.0.md)

- SHA-256: 713588c2d2fb2b1de7d8052159220262458e990703c0fdaa77b68a015d9007d0
- العناوين:
  - # AF-02B — Candidate Registry v2 Migration Closeout
  - ## Scope
  - ## Migration rules
  - ## Validation
  - ## Canonical evidence linked
  - ## Conservative migration decisions
  - ## Safety
  - ## Exit state

### [docs/research/alpha-factory/ALPHA-FACTORY-MASTER-PLAN-v1.0.md](../../docs/research/alpha-factory/ALPHA-FACTORY-MASTER-PLAN-v1.0.md)

- SHA-256: c77bdcc57edb923845f9df9bcb35a06922d1ad12fd02367022531c0fbc7705bf
- العناوين:
  - # YATL Alpha Factory — Master Plan v1.0
  - ## 1. North-star objective
  - ## 2. Non-negotiable boundaries
  - ## 3. Three-plane architecture
  - ### Plane A — Alpha Discovery
  - ### Plane B — Adjudication
  - ### Plane C — Forward & Capital
  - ## 4. Alpha-family map
  - ## 5. Candidate lifecycle
  - ## 6. Program stages and gates
  - ### AF-00 — Program Governance & Architecture Lock
  - ### AF-01 — Opportunity Data Foundation
  - ### AF-02 — Alpha Taxonomy & Candidate Registry v2
  - ### AF-03 — Research Intake / Opportunity Sweep
  - ### AF-04 — Standalone Alpha Development
  - ### AF-05 — Robust Search & False-Discovery Control
  - ### AF-06 — Independence, Correlation & Opportunity-Coverage Gate
  - ### AF-07 — Portfolio / Ensemble Laboratory
  - ### AF-08 — Fresh OOS Adjudication
  - ### AF-09 — Crisis / Regime / Adversarial Certification
  - ### AF-10 — Independent Audit
  - ### AF-11 — Forward Opportunity Validation
  - ### AF-12 — Capacity & Capital-Scaling Research
  - ### AF-13 — Adaptive Research Loop
  - ## 7. Two-speed execution model
  - ### Fast lane — Discovery
  - ### Hard lane — Promotion
  - ## 8. Opportunity-preservation doctrine
  - ## 9. Billion-scale architecture principle
  - ## 10. Current canonical position — 2026-09-27

### [docs/research/alpha-factory/BLIND-SPOT-AND-CONDITIONAL-EDGE-GOVERNANCE-v1.0.md](../../docs/research/alpha-factory/BLIND-SPOT-AND-CONDITIONAL-EDGE-GOVERNANCE-v1.0.md)

- SHA-256: e0f4289d74364fd1abe9e70fe3f2241db55a00b3eea583db9e16cd0a87889839
- العناوين:
  - # YATL Alpha Factory — Blind-Spot & Conditional-Edge Governance v1.0
  - ## 1. Failure classification
  - ## 2. Two economic deployment profiles
  - ### ALL_REGIME_EDGE
  - ### REGIME_CONDITIONAL_EDGE
  - ### UNKNOWN_EDGE_SCOPE
  - ## 3. Conditional-edge certification
  - ## 4. Mandatory rejection review
  - ## 5. Blind-Spot / Assumption Audit
  - ## 6. Required red-team questions
  - ## 7. Multiple-testing accounting
  - ## 8. Benchmark ladder
  - ## 9. Signal / sizing / execution attribution
  - ## 10. Strategy decay lifecycle
  - ## 11. Early capacity sanity check
  - ## 12. Venue / quote-asset dependence
  - ## 13. Work-token conservation rule
  - ## 14. Current six-survivor interpretation
  - ## 15. Safety boundary

### [docs/research/alpha-factory/EXECUTION-BOARD.md](../../docs/research/alpha-factory/EXECUTION-BOARD.md)

- SHA-256: 865a6545e18108c37eaff2df2df2de796dd237c42fb9570b9652396562da159b
- العناوين:
  - # YATL Alpha Factory — Execution Board
  - ## Current position
  - ### CLOSED — AF-00 Governance Closeout
  - ### CANONICAL CLOSED — GEN2-001
  - ### CANONICAL CLOSED — GEN2-002
  - ## CLOSED — AF-03A Source Unblock Sprint
  - ### CANONICAL CLOSED — GEN2-003 / RIE-CAND-0027
  - ## PARALLEL DESIGN LANE — AF-01 / AF-02
  - ### AF-01 Opportunity Data Design
  - ### AF-02 Registry v2
  - ## AFTER THAT — AF-03B Independent Alpha Sweep #2
  - ## Locked gates
  - ### AF-07 Portfolio / Ensemble
  - ### AF-08 Fresh OOS
  - ### AF-09 Crisis Certification
  - ### AF-10 Independent Audit
  - ### AF-11 Forward Opportunity Validation
  - ### AF-12 Capacity / Capital Scaling
  - ### Live
  - ## Parallel P10 lane
  - ## Work-unit discipline
  - ## Director command semantics
  - ## Current immediate queue
  - ## Execution mode checkpoint
  - ## Cross-cutting governance — Blind spots / conditional edges
  - ### Work conservation
  - ## Mass Candidate Factory status — 2026-09-27
  - ### MCF-00 — CLOSED
  - ### MCF-01 — CLOSED
  - ### MCF-02 — IMPLEMENTATION ACCEPTED / MERGED

### [docs/research/alpha-factory/EXECUTION-MODE-MATRIX-v1.0.md](../../docs/research/alpha-factory/EXECUTION-MODE-MATRIX-v1.0.md)

- SHA-256: 6d2a4e8f692b8b011cb8f5da76e3a1583e9729cf26f92e7e11fd2edd5dde32ca
- العناوين:
  - # YATL Alpha Factory — Execution Mode Matrix v1.0
  - ## 1. Execution modes
  - ### CHAT_DIRECTOR
  - ### WORK_REQUIRED
  - ### ASTRA_REQUIRED
  - ### WORK_AND_ASTRA_REQUIRED
  - ## 2. Mandatory warning gate
  - ## 3. Master Plan split into work packages
  - ## 4. Hard rules for sealed/scarce evidence
  - ## 5. Astra trigger accounting
  - ## 6. Current routing from 2026-09-27
  - ## 7. Work-token conservation override — 2026-09-27
  - ## 8. Mass Candidate Factory execution routing

### [docs/research/alpha-factory/MASS-CANONICAL-CANDIDATE-FACTORY-v1.0.md](../../docs/research/alpha-factory/MASS-CANONICAL-CANDIDATE-FACTORY-v1.0.md)

- SHA-256: 60725fc7d3dd0e33fcfc3473373ae3d3ba9d7c2afb91821867491376613d635b
- العناوين:
  - # YATL Alpha Factory — Mass Canonical Candidate Factory v1.0
  - ## 1. Strategic shift
  - ## 2. Scale target
  - ## 3. Candidate identity
  - ## 4. Candidate sources
  - ### A. Source-derived canonical families
  - ### B. Mechanism-derived internal families
  - ### C. Negative-evidence salvage children
  - ### D. Control/baseline families
  - ## 5. Required family diversity
  - ## 6. No one-PR-per-candidate architecture
  - ## 7. Deterministic candidate generator
  - ## 8. Candidate-generation rules
  - ## 9. High-throughput execution engine
  - ### SCREENING
  - ### EXACT_RECOMPUTE
  - ## 10. Throughput calibration before 100k
  - ## 11. Filter cascade
  - ### F0 — Structural validity
  - ### F1 — Minimum opportunity
  - ### F2 — After-cost Development economics
  - ### F3 — Temporal robustness
  - ### F4 — Neighbor stability
  - ### F5 — Multiple-testing correction
  - ### F6 — Duplication / correlation
  - ### F7 — Mechanism survivor freeze
  - ### F8 — Fresh OOS
  - ### F9 — Conditional/all-regime certification
  - ### F10 — Independent audit / Forward
  - ## 12. No fixed survivor quota

### [docs/research/alpha-factory/MCF-01-FAMILY-MANIFEST-SPEC-v1.0.md](../../docs/research/alpha-factory/MCF-01-FAMILY-MANIFEST-SPEC-v1.0.md)

- SHA-256: cd34192071163261847a37dbbf5f3e699a62df26b6686bd51e7ca1a76f7edba3
- العناوين:
  - # YATL MCF-01 — Family Manifest & Canonical Candidate Specification v1.0
  - ## 1. Purpose
  - ## 2. Family manifest identity
  - ## 3. Canonical candidate identity
  - ## 4. Parameter-domain types
  - ## 5. Structural constraints
  - ## 6. Signal / entry / exit / sizing separation
  - ## 7. Market scope
  - ## 8. Data dependency binding
  - ## 9. Generation budgets
  - ## 10. Broad-discovery diversity gate
  - ## 11. Screening vs exact recompute
  - ### SCREENING
  - ### EXACT_RECOMPUTE
  - ## 12. Canonical result states
  - ## 13. Negative-evidence retention
  - ## 14. Family-level failure learning
  - ## 15. Initial family catalog
  - ## 16. Initial calibration generation
  - ## 17. 10k expansion gate
  - ## 18. 100k expansion gate
  - ## 19. No same-evidence adaptive search
  - ## 20. Execution routing
  - ## 21. Safety boundary

### [docs/research/alpha-factory/MCF-02-ENGINE-IMPLEMENTATION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/MCF-02-ENGINE-IMPLEMENTATION-CONTRACT-v1.0.md)

- SHA-256: 476bd3fda405c9aff047d2b86837ced1a8245e339a8a27df8d9b9fa5826e3378
- العناوين:
  - # YATL MCF-02 — Mass Candidate Engine Implementation Contract v1.0
  - ## 1. Purpose
  - ## 2. Required package structure
  - ## 3. Manifest validator
  - ## 4. Deterministic generator
  - ## 5. Batch identity
  - ## 6. Sharding
  - ## 7. Shared feature cache
  - ## 8. Screening numerical engine
  - ## 9. Screening vs exact recompute safety
  - ## 10. Engineering calibration is non-selection
  - ## 11. Production screening stages
  - ## 12. Result ledger
  - ## 13. Batch reconciliation
  - ## 14. Safety
  - ## 15. Evidence path allowlist
  - ## 16. Performance architecture
  - ## 17. Concurrency
  - ## 18. Initial family implementation scope
  - ## 19. No strategy DSL free-for-all
  - ## 20. Cost model
  - ## 21. Exact accounting
  - ## 22. Tests
  - ## 23. CI acceptance
  - ## 24. First runtime after implementation
  - ## 25. Production gate
  - ## 26. Work-token policy

### [docs/research/alpha-factory/MCF-02-IMPLEMENTATION-CLOSEOUT-v1.0.md](../../docs/research/alpha-factory/MCF-02-IMPLEMENTATION-CLOSEOUT-v1.0.md)

- SHA-256: 4f3ad2b221f89922e5a95a03a1d64c9782d710319e0c37bb89a9bf16a057b852
- العناوين:
  - # MCF-02 Mass Candidate Engine — Implementation Closeout
  - ## Implementation scope
  - ## Determinism / reconciliation
  - ## Numerical calibration
  - ## Engineering calibration
  - ## Tests
  - ## Evidence boundary
  - ## Interpretation
  - ## Next production prerequisites

### [docs/research/alpha-factory/MCF-03-04-IMPLEMENTATION-CLOSEOUT-v1.0.md](../../docs/research/alpha-factory/MCF-03-04-IMPLEMENTATION-CLOSEOUT-v1.0.md)

- SHA-256: 1f9fdc1e66094d261aece08760f2b79ee1f1e21ed7432a9750b41fc8ed328cb4
- العناوين:
  - # MCF-03 / MCF-04 — Implementation Closeout v1.0
  - ## Accepted repository state
  - ## Accepted implementation scope
  - ## Evidence boundary
  - ## Next checkpoint

### [docs/research/alpha-factory/MCF-03-PRODUCTION-INTEGRATION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/MCF-03-PRODUCTION-INTEGRATION-CONTRACT-v1.0.md)

- SHA-256: 3ff14c28e2f34dda0fc81849de78a57b67a78e6d59163c9b95184bf6a8733183
- العناوين:
  - # MCF-03 — Production Universe Integration & Development Runner Contract v1.0
  - ## 1. Goal
  - ## 2. Versioning
  - ## 3. Candidate tested object
  - ## 4. Universe binding
  - ## 5. Development clock
  - ## 6. Execution semantics
  - ## 7. Comparable per-symbol accounting
  - ## 8. Cost policy
  - ## 9. F1 opportunity gates
  - ## 10. F2 after-cost economics
  - ## 11. F3 temporal robustness
  - ## 12. Result series required for MCF-04
  - ## 13. Family execution scope
  - ## 14. Pre-outcome manifest gate
  - ## 15. Screening and exact recompute
  - ## 16. Outputs
  - ## 17. Safety

### [docs/research/alpha-factory/MCF-04-STATISTICAL-ADJUDICATION-CONTRACT-v1.0.md](../../docs/research/alpha-factory/MCF-04-STATISTICAL-ADJUDICATION-CONTRACT-v1.0.md)

- SHA-256: dd69015f4a2bf9ded046891e663b44bec405abd37e1bbfde02d8cbc685f114a4
- العناوين:
  - # MCF-04 — Neighbor Stability, Multiple Testing & Cluster Adjudication v1.0
  - ## 1. Purpose
  - ## 2. F4 parameter-neighbor stability
  - ## 3. Daily return matrix
  - ## 4. Effective trial count
  - ## 5. Deflated Sharpe Ratio
  - ## 6. Probability of Backtest Overfitting
  - ## 7. Reality-check diagnostic
  - ## 8. F6 duplication / common-factor clustering
  - ## 9. Representative selection inside cluster
  - ## 10. Cross-family independence
  - ## 11. F7 exact survivor freeze
  - ## 12. Zero survivor is valid
  - ## 13. Negative evidence
  - ## 14. Implementation gate

### [docs/research/alpha-factory/MCF-PROD-001-CAPACITY-BENCHMARK-GATE-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-CAPACITY-BENCHMARK-GATE-v1.0.md)

- SHA-256: 0f8a000835e2c3d16b11c207f6bf782e1b1e124f2ab00f504c4c8ac7fd2c25c7
- العناوين:
  - # MCF-PROD-001 Capacity Benchmark Gate — v1.0
  - ## Purpose
  - ## Authoritative input
  - ## Fixed benchmark sample
  - ## Runtime authorization
  - ## Output boundary
  - ## Scientific boundary
  - ## Safety
  - ## Acceptance sequence
  - ## VPS OOM incident — 2026-09-30
  - ## Second VPS OOM incident — 2026-10-01
  - ## Third VPS OOM incident — 2026-10-01, after process isolation
  - ## Fourth OOM incident — one-time memory diagnostic
  - ## Fifth OOM incident — post-cache-remediation diagnostic

### [docs/research/alpha-factory/MCF-PROD-001-CLASSIFICATION-WAVE-001.md](../../docs/research/alpha-factory/MCF-PROD-001-CLASSIFICATION-WAVE-001.md)

- SHA-256: 2ad4d296f3f011139e0e6f6ba5a5f147bc3113484cf1fb32a76d6c2d2a423d3f
- العناوين:
  - # MCF-PROD-001 — Historical Product Classification Wave 001
  - ## 1. Purpose
  - ## 2. Why 176
  - ## 3. Required evidence record
  - ## 4. Source admissibility hierarchy
  - ### Tier A — preferred
  - ### Tier B — acceptable with review
  - ### Tier C — fallback
  - ## 5. Prohibited inference
  - ## 6. Acquisition output
  - ## 7. Wave closeout
  - ## 8. Safety boundary
  - ## 9. Execution-mode gate

### [docs/research/alpha-factory/MCF-PROD-001-CLASSIFICATION-WAVE-002.md](../../docs/research/alpha-factory/MCF-PROD-001-CLASSIFICATION-WAVE-002.md)

- SHA-256: 1fe343646ce9742ef8756084ce8e60ce0f5aad32011d376ea168ff1a18e09480
- العناوين:
  - # MCF-PROD-001 — Historical Product Classification Wave 002
  - ## 1. Purpose
  - ## 2. Frozen input
  - ## 3. Evidence contract
  - ## 4. Closeout rule
  - ## 5. Safety boundary

### [docs/research/alpha-factory/MCF-PROD-001-DISTRIBUTED-EXECUTION-FOUNDATION-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-DISTRIBUTED-EXECUTION-FOUNDATION-v1.0.md)

- SHA-256: bd55587e8b3b201fa8f67cc62cce0d1cf5bea4a787e9c91c296ced58a42b4a32
- العناوين:
  - # MCF-PROD-001 Distributed Execution Foundation — v1.0
  - ## Objective
  - ## Frozen work partition
  - ## Pause / resume / crash recovery
  - ## Three-node simultaneous execution
  - ## Coordinator
  - ## Worker credentials
  - ## Result artifacts
  - ## Auto-ingest target
  - ## Hostinger role
  - ## Bounded-memory requirement
  - ## Runner-input refreeze dependency
  - ## Scientific invariants
  - ## Current authorization
  - ## Post-PR-175 process lifetime correction — 1 October 2026
  - ## Compact result transport
  - ## Director recovery audit — 30 September 2026
  - ## Process-isolation incident and current runtime hold

### [docs/research/alpha-factory/MCF-PROD-001-FEATURE-CACHE-MEMORY-REMEDIATION-001.md](../../docs/research/alpha-factory/MCF-PROD-001-FEATURE-CACHE-MEMORY-REMEDIATION-001.md)

- SHA-256: 4534847b828198123f50e84106a8a17bc615798b4c7b8b5d44ae21e3ce1e5c2e
- العناوين:
  - # MCF-PROD-001 feature-cache memory remediation
  - ## Fourth incident: one-time diagnostic OOM
  - ## Repository audit and bounded change
  - ## Synthetic memory evidence
  - ## Equivalence and safety tests
  - ## Remaining risks and Director hold

### [docs/research/alpha-factory/MCF-PROD-001-FEATURE-SIGNAL-MEMORY-REMEDIATION-001.md](../../docs/research/alpha-factory/MCF-PROD-001-FEATURE-SIGNAL-MEMORY-REMEDIATION-001.md)

- SHA-256: 49a5041731adbf3297440ae72a9daafe5e7aba56e937d5ac7852266cae3f9f5f
- العناوين:
  - # MCF-PROD-001 feature-signal memory remediation
  - ## Independently derived frozen ninth candidate
  - ## Evidence and root cause
  - ## Minimal changes and ownership boundary
  - ## Synthetic memory measurements
  - ## Semantic and safety evidence
  - ## Potential next bottlenecks and Director hold

### [docs/research/alpha-factory/MCF-PROD-001-HISTORICAL-PRODUCT-CLASSIFICATION-FRONTIER-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-HISTORICAL-PRODUCT-CLASSIFICATION-FRONTIER-v1.0.md)

- SHA-256: f8b0bd79f4bb83d03d51e611473ecbbb1b41001468c59d3624446aec9dc136cd
- العناوين:
  - # MCF-PROD-001 — Historical Product Classification Frontier v1.0
  - ## 1. Objective
  - ## 2. Frozen universe rule
  - ## 3. Exact frontier semantics
  - ## 4. Empty / sparse months
  - ## 5. Historical product evidence
  - ### Acceptable source hierarchy
  - ## 6. Acquisition wave discipline
  - ## 7. Binding output semantics
  - ## 8. Safety
  - ## 9. Acceptance gates
  - ## 10. Next gate

### [docs/research/alpha-factory/MCF-PROD-001-MONTHLY-MEMBERSHIP-FREEZE-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-MONTHLY-MEMBERSHIP-FREEZE-v1.0.md)

- SHA-256: 8b8600a4cf1478e8a767800c8da412b3c0896fb5c48db9c7c149a76fb0039070
- العناوين:
  - # MCF-PROD-001 — Monthly Point-in-Time Membership Freeze v1.0
  - ## هدف
  - ## ورودی پذیرفته‌شده
  - ## معنای classification_complete=false
  - ## خروجی
  - ## ماه خالی
  - ## مرحله بعد
  - ## قفل‌های ایمنی

### [docs/research/alpha-factory/MCF-PROD-001-PRE-RUN-DOMAIN-AUDIT-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-PRE-RUN-DOMAIN-AUDIT-v1.0.md)

- SHA-256: a7716da64b1f571a66f088c9e81edb192e0f51f4f68c0a2a2871ea2c1fffa252
- العناوين:
  - # MCF-PROD-001 — Pre-Run Domain Audit v1.0
  - ## Frozen counts
  - ## Concentration
  - ## Lineage / salvage audit
  - ## Deferred family
  - ## Pre-performance implementation rule
  - ## Evidence boundary

### [docs/research/alpha-factory/MCF-PROD-001-PRODUCTION-BINDING-PREFLIGHT-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-PRODUCTION-BINDING-PREFLIGHT-v1.0.md)

- SHA-256: 3ffca0c8cbd0aa4d26f1ec68324b912b3847c997e833ddf103c8e408c4802d8a
- العناوين:
  - # MCF-PROD-001 — Production Binding Preflight v1.0
  - ## Accepted inputs
  - ## Bias rule
  - ## First VPS run — audit only
  - # Resolve the frozen P-A inventory copy by its accepted raw-file SHA.
  - ## Classification map
  - ## Memory behavior
  - ## Safety
  - ## Next gate
  - ## Classification-neutral liquidity frontier
  - ### Preliminary real-P-C diagnostic

### [docs/research/alpha-factory/MCF-PROD-001-RUNTIME-INPUT-CONTRACT-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-RUNTIME-INPUT-CONTRACT-v1.0.md)

- SHA-256: c0fdca33379293efbf21e076fd5755e0f2102dc3970ea2d51ebd8f5f046be773
- العناوين:
  - # MCF-PROD-001 runtime data and runner-input freeze — v1.0
  - ## Accepted identities
  - ## Deterministic data contract
  - ## Runner-input contract
  - ## VPS preparation — no performance
  - ## Observed VPS acceptance evidence — 2026-09-30
  - ## Safety and acceptance

### [docs/research/alpha-factory/MCF-PROD-001-SINGLE-CANDIDATE-MEMORY-DIAGNOSTIC-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-SINGLE-CANDIDATE-MEMORY-DIAGNOSTIC-v1.0.md)

- SHA-256: aa90008626ff12026c70feea36d4499b948f219e74060c99eddb02f04b8754f4
- العناوين:
  - # MCF-PROD-001 single-candidate peak-memory diagnostic
  - ## Frozen target
  - ## Architecture and actual stages
  - ## Exact output contract
  - ## Kill-safe persistence
  - ## Separate future authorization contract
  - ## Code identity and acceptance hold

### [docs/research/alpha-factory/MCF-PROD-001-VPS-FREEZE-MATERIALIZATION-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-VPS-FREEZE-MATERIALIZATION-v1.0.md)

- SHA-256: fb082a91b92ff5031f326194aa392d5c90a0dfed4e60ccf9b892cb0124274dcf
- العناوين:
  - # MCF-PROD-001 — VPS Pre-Outcome Freeze Materialization v1.0
  - ## Accepted source state
  - ## VPS commands
  - ## Materialized artifacts
  - ## Safety boundary
  - ## Gate to the Development run

### [docs/research/alpha-factory/MCF-PROD-001-WORKPC-SETUP-v1.0.md](../../docs/research/alpha-factory/MCF-PROD-001-WORKPC-SETUP-v1.0.md)

- SHA-256: 7ede48b7d25e97353128187664d358b0718a5ad705c4e0b1e1ea758588f7c5ba
- العناوين:
  - # MCF-PROD-001 work-PC setup — 1 October 2026
  - ## First check at the office (Windows)
  - ## VPS check from the existing SSH session
  - ## After explicit PR acceptance
  - ## Current operational limits

### [docs/research/crisis-lab/CRL-000-CHARTER.md](../../docs/research/crisis-lab/CRL-000-CHARTER.md)

- SHA-256: 9477495f3bed0121aff89b50e6cc030a806cb932b5410714209bb6e4c0ee53ee
- العناوين:
  - # CRL-000 — Charter and isolation
  - ## Required invariants
  - ## P10 isolation inventory
  - ## Holdout boundary
  - ## Timestamp and leakage boundary
  - ## CRL-000 audit result

### [docs/research/crisis-lab/CRL-001-EVENT-CATALOG.md](../../docs/research/crisis-lab/CRL-001-EVENT-CATALOG.md)

- SHA-256: bdcab8d191ad1e6fadd0cbebde95190cebfeaa50ef8ba52715c779cd12b763b4
- العناوين:
  - # CRL-001 — Versioned Crisis Event Catalog
  - ## Catalog semantics
  - ## Frozen v0.1 window templates
  - ## Required market-data profile
  - ## Initial Crisis Museum — v0.1.0
  - ## Development vs blind holdout
  - ## Source/timestamp findings that matter
  - ## Leakage rules
  - ## CRL-001 exit gate

### [docs/research/crisis-lab/CRL-002-DATA-ACQUISITION.md](../../docs/research/crisis-lab/CRL-002-DATA-ACQUISITION.md)

- SHA-256: ea3cbb2955f9a37b7eef64d50d2354c8b07a16f004ec76f5699045e48f8ed1f0
- العناوين:
  - # CRL-002 — Data Acquisition & Provenance
  - ## Scope
  - ## Authoritative source order
  - ### A. Primary bulk source — Binance Public Data
  - ### B. Independent verification/fallback — public market-data REST
  - ## Timestamp-unit rule
  - ## Known Binance monthly archive divergences
  - ## Verified exchange-wide gaps
  - ## Exact range semantics
  - ## Runtime layout
  - ## P10 hard isolation
  - ## Holdout handling
  - ## Provenance record — minimum fields
  - ## 1m extension policy
  - ## VPS execution target
  - ## Runtime acceptance evidence — 2026-09-23
  - ## CRL-002 exit status

### [docs/research/crisis-lab/CRL-002-VPS-RUNBOOK.md](../../docs/research/crisis-lab/CRL-002-VPS-RUNBOOK.md)

- SHA-256: 9dc60a85767115d7a45805184ec822744fd5e0bf315b07e4aac4d70e7be3c3b8
- العناوين:
  - # CRL-002 VPS Runbook — Historical Data Acquisition
  - ## Preconditions
  - ## 1. Update the repository
  - ## 2. Record external no-P10-write evidence
  - ## 3. No-network plan check
  - ## 4. Acquire one event
  - ## 5. Blind Holdout handling
  - ## 6. Re-check P10 hashes
  - ## 7. CRL-002 runtime acceptance evidence

### [docs/research/crisis-lab/CRL-003-DATA-QUALITY-MANIFEST.md](../../docs/research/crisis-lab/CRL-003-DATA-QUALITY-MANIFEST.md)

- SHA-256: 57d1a37ef806c40140a6a9102373399f731ea7cc9b11a961d72215810cd06b9d
- العناوين:
  - # CRL-003 — Data quality and canonical manifests
  - ## Active execution order
  - ## v0.1.0 implementation
  - ## CRL-E003 real VPS quality evidence — 2026-09-24
  - ## CRL-003 implementation / pilot gate

### [docs/research/crisis-lab/CRL-004-HISTORICAL-REPLAY.md](../../docs/research/crisis-lab/CRL-004-HISTORICAL-REPLAY.md)

- SHA-256: 4cafcf5ab3d3a343783a3894664992a7f48d380c404670f42e2dbec76d1b441b
- العناوين:
  - # CRL-004 — Historical point-in-time replay
  - ## v0.1.0 core replay contract
  - ## CRL-003-verified source-gap semantics
  - ## First real target
  - ## Real CRL-E003 replay evidence — 2026-09-24

### [docs/research/crisis-lab/CRL-005-CONTROLS-BASELINES.md](../../docs/research/crisis-lab/CRL-005-CONTROLS-BASELINES.md)

- SHA-256: 08833204b5b49022ddf1274495ce2e90fce11bdcbfb5bbf70f0bdb74ede81343
- العناوين:
  - # CRL-005 — Control windows and baselines
  - ## Why ordinary market data is required
  - ## Unbiased ordinary controls
  - ## Strategy-active ordinary diagnostics
  - ## Historical ordinary → crisis transition
  - ## Baselines
  - ## Ordinary control replay runtime
  - ### CRL-003-verified source gaps inside controls
  - ## Strategy-active diagnostic runtime
  - ## Strategy-active runtime scalability gate
  - ## Continuous multi-year trading report

### [docs/research/crisis-lab/CRL-006-SYNTHETIC-STRESS.md](../../docs/research/crisis-lab/CRL-006-SYNTHETIC-STRESS.md)

- SHA-256: b1108d365a9c69a44c26ca190928323c21b972e48d68cc636665ef56d8a7a813
- العناوين:
  - # CRL-006 — Synthetic adversarial stress matrix\n\nStatus: **OPEN-POSITION SHOCK MATRIX PREREGISTERED / 006A RUNTIME IMPLEMENTED — VALIDATION PENDING**
  - ## Open-position sudden-shock track
  - ## Registered open-position matrix
  - ### CRL-006A — Immediate open-position shock
  - ### CRL-006B — Post-shock continuation
  - ## CRL-006A runtime

### [docs/research/crisis-lab/CRL-007-SEVERITY-RANDOM-WINDOWS.md](../../docs/research/crisis-lab/CRL-007-SEVERITY-RANDOM-WINDOWS.md)

- SHA-256: c0ef208d6f03468ea1a77ae4c155cc0d0d322ccede89be20a6f893a1c5337dee
- العناوين:
  - # CRL-007 — Severity model and random windows

### [docs/research/crisis-lab/CRL-008-SHADOW-CHALLENGER.md](../../docs/research/crisis-lab/CRL-008-SHADOW-CHALLENGER.md)

- SHA-256: 97e07351145bf0afc9118bb0398c5eef08248a56363fb73ff04de81afb2babe4
- العناوين:
  - # CRL-008 — Shadow challenger and ablation track

### [docs/research/crisis-lab/CRL-009-SURVIVAL-CERTIFICATE.md](../../docs/research/crisis-lab/CRL-009-SURVIVAL-CERTIFICATE.md)

- SHA-256: 258bf91ff5870c7cc270db20ac49e1ec11a866459ad1c8f90a2466228a65840b
- العناوين:
  - # CRL-009 — YATL Survival Certificate specification

### [docs/research/crisis-lab/CRL-010-INDEPENDENT-AUDIT.md](../../docs/research/crisis-lab/CRL-010-INDEPENDENT-AUDIT.md)

- SHA-256: c645f09abc4abe66faa16712d56981520855fc41427fd8ce10810bf6a17b1878
- العناوين:
  - # CRL-010 — Independent final research audit

### [docs/research/crisis-lab/DIRECTORY-LAYOUT.md](../../docs/research/crisis-lab/DIRECTORY-LAYOUT.md)

- SHA-256: 77435c376b3fea4ea88cc3b082adf6608d158ca3f7400657c98ef9fd90da9d4d
- العناوين:
  - # Crisis Lab directory layout

### [docs/research/crisis-lab/README.md](../../docs/research/crisis-lab/README.md)

- SHA-256: 47e59b9d9add03251a0ddd24879185ee0ac128dcd510bc96f5aeaa683bb0be79
- العناوين:
  - # YATL Crisis & Regime Stress Lab
  - ## Ordered checkpoints

### [docs/research/crisis-lab/RESEARCH-LOG.md](../../docs/research/crisis-lab/RESEARCH-LOG.md)

- SHA-256: 0a7dd74ccd167a1812fc5a706b7a6673dc4eaedf8592d4e87b261ee35b49d346
- العناوين:
  - # Crisis Lab Research Log
  - ## 2026-09-22
  - ## 2026-09-23
  - ## 2026-09-24

### [docs/research/crisis-lab/RESULTS-INDEX.md](../../docs/research/crisis-lab/RESULTS-INDEX.md)

- SHA-256: a93426036ab219ff3eb351045fe34eeb24b86fc6bf50f72cb9eb5374315555d2
- العناوين:
  - # Crisis Lab Results Index
  - ## Registered research evidence
  - ## Active / not yet produced

### [docs/research/EXAADO_SMC_RESEARCH_2026-12-06.md](../../docs/research/EXAADO_SMC_RESEARCH_2026-12-06.md)

- SHA-256: ea1d2b041263e2609cfdfa964470303b2072175768d35bdec41740b206b2c903
- العناوين:
  - # بحث إكسادو ومنهج SMC — 2026-12-06
  - ## الهدف
  - ## مصادر الشركة المنشورة
  - ## ما ثبت وما لم يثبت
  - ### مثبت من صفحات الموقع
  - ### غير مثبت بعد
  - ## خطة الاختبار المقترحة — غير منفذة
  - ## الحالة عند 2026-12-06
  - ## الخطوة التالية

### [docs/research/generation-2/GEN2-003-CANONICAL-CLOSEOUT-v0.1.0.md](../../docs/research/generation-2/GEN2-003-CANONICAL-CLOSEOUT-v0.1.0.md)

- SHA-256: a20e56f3b8f9cfa19ce609d8ea7ae0327d327284e07cc34ff547500cb35c36e4
- العناوين:
  - # GEN2-003 Canonical Closeout — Downside Volatility Scaling
  - ## Outcome
  - ## Economics
  - ## Blind-Spot classification
  - ## What failed
  - ## What did not fail
  - ## Salvage review
  - ## Evidence boundary
  - ## Queue consequence

### [docs/research/generation-2/GEN2-003-PRE-RUN-BLIND-SPOT-REVIEW-v0.1.0.md](../../docs/research/generation-2/GEN2-003-PRE-RUN-BLIND-SPOT-REVIEW-v0.1.0.md)

- SHA-256: df5fa96f7cb61f6c89d34d1f4e378ae742b58236a91238411f706f12951e1586
- العناوين:
  - # GEN2-003 Pre-Run Blind-Spot Review v0.1.0
  - ## 1. Research claim under test
  - ## 2. Blind-spot conclusions before outcome
  - ### A. Correlated-family interpretation
  - ### B. Conditional-edge interpretation
  - ### C. Opportunity-starvation risk
  - ### D. Comparator fairness
  - ### E. Gross estimator vs after-cost adjudication
  - ### F. Missing-data / stale-scale risk
  - ### G. Small expanding-window normalization
  - ### H. Fold concentration
  - ### I. Multiple-testing context
  - ### J. Signal / sizing attribution
  - ### K. Capacity and market impact
  - ### L. Venue / quote-asset dependence
  - ### M. Strategy decay
  - ### N. Profit-factor infinity semantics
  - ### O. Temporal opportunity concentration
  - ### P. Fold reset semantics
  - ## 3. Pre-outcome interpretation lock
  - ### If proposal gate PASS
  - ### If proposal gate FAIL
  - ### If structurally invalidated before economics
  - ## 4. Authorization conclusion

### [docs/research/historical-strategy-search/README.md](../../docs/research/historical-strategy-search/README.md)

- SHA-256: a8c336bbcea2b568b04f691e54b0a861d9f7a1bc6e666b66c94273b894d55489
- العناوين:
  - # YATL Historical Strategy Search Engine (HSSE)
  - ## HSSE-001 — Search Protocol & Data Boundaries
  - ### Historical evidence partitions
  - ### Search budget
  - ### Development survivor gate
  - ### No holdout recycling
  - ## HSSE-002 — Deterministic Search Runner
  - ## HSSE-003 — Exact Recompute, Plateau Check, Survivor Ranking
  - ## HSSE-004A — Survivor Freeze

### [docs/research/market-access/MARKET-ACCESS-ACCOUNT-FUNDING-RESEARCH-2026-12-04.md](../../docs/research/market-access/MARKET-ACCESS-ACCOUNT-FUNDING-RESEARCH-2026-12-04.md)

- SHA-256: 96806bc9d4dc0553db25dde14111dd75db78748297c86bbe27f7a706ddc3e52e
- العناوين:
  - # بحث السوق والوصول القانوني والحساب والإيداع والسحب
  - ## 1. الخلاصة التنفيذية
  - ## 2. لقطة السوق — 2026-12-03
  - ### ما أظهرته المصادر
  - ### القراءة التشغيلية
  - ## 3. الدول والإقامة القانونية
  - ### القاعدة العامة
  - ### تركيا — الحالة التي تستحق الفحص أولاً إذا كانت الإقامة القانونية في تركيا
  - ### الدول الأخرى
  - ## 4. فتح الحساب — الإجراء المقترح عند اجتياز التحقق القانوني
  - ## 5. الإيداع والسحب بالعملة التقليدية
  - ### الإيداع بالليرة التركية — ما تنشره Binance TR كمثال تشغيلي، لا كتوصية
  - ### السحب بالليرة التركية
  - ## 6. تحويل العملات المشفرة بين المحافظ والمنصات
  - ## 7. الضرائب والسجلات
  - ## 8. ما يسمح به YATL حالياً وما لا يسمح به
  - ### الترتيب الآمن للمراحل
  - ## 9. فجوات البحث المفتوحة
  - ## 10. المصادر
  - ### مصادر رسمية/أولية
  - ### مصادر السوق
  - ## 11. سجل القرار

### [docs/research/market-access/SYRIA-RESIDENT-ACCOUNT-ROUTE-2026-12-04.md](../../docs/research/market-access/SYRIA-RESIDENT-ACCOUNT-ROUTE-2026-12-04.md)

- SHA-256: 1c1279652256cdaacd105f16b613c51735e98cb57bb466df61d9abbecc5da947
- العناوين:
  - # مسار الحساب للمقيم في سوريا مع وجود قريب في تركيا
  - ## 1. النتيجة الأهم
  - ## 2. وضع العقوبات
  - ## 3. لماذا لا نستخدم حساب الأخت كبديل؟
  - ### Binance TR
  - ### Binance P2P
  - ## 4. المسار المبدئي الأكثر نظافة
  - ## 5. ما دور الأخت الممكن؟
  - ## 6. حدود هذا البحث
  - ## 7. القرار
  - ## 8. سجل المصادر الرسمية

### [docs/research/market-education/VIDEO-LEARNING-NOTES-2026-12-04.md](../../docs/research/market-education/VIDEO-LEARNING-NOTES-2026-12-04.md)

- SHA-256: cd8eb1eaf0ef60bb6812f8b985d41fcf23e49829dff62a11f161d6e3695cfdbf
- العناوين:
  - # ملاحظات تعليمية من تفريغات فيديوهات التداول
  - ## 1. خريطة المواد الواردة
  - ## 2. وقف الخسارة: المبادئ المستخلصة
  - ## 3. البدائل الثلاثة التي ناقشها المتحدث
  - ### 3.1 التحوّط (Hedge)
  - ### 3.2 التبريد أو متوسط التكلفة (Averaging Down)
  - ### 3.3 عقد صغير جداً والانتظار الطويل
  - ## 4. البيع على المكشوف (Short Position)
  - ## 5. هل التداول مصدر دخل؟
  - ## 6. تحويل المعرفة إلى قواعد قابلة للاختبار
  - ## 7. حدود المصدر وما يحتاج تحققاً
  - ## 8. حالة الإدخال في YATL

### [docs/research/model-lab/ATRIA-CAMPAIGN-v0.1.0.md](../../docs/research/model-lab/ATRIA-CAMPAIGN-v0.1.0.md)

- SHA-256: 5f553fd84cebceb5afaf4162a2f6712f3a29daefdfd27fd0d88cf558e55f42bb
- العناوين:
  - # Atria Research Campaign Runner v0.1.0
  - ## Plan first
  - ## Explicit run

### [docs/research/model-lab/ATRIA-WORKER-v0.1.0.md](../../docs/research/model-lab/ATRIA-WORKER-v0.1.0.md)

- SHA-256: 6cfd6f82c40be0d0dfd08bdc9ebaa8a31175ca8afc7a52434906abe59f6ba92e
- العناوين:
  - # YATL Atria Research Model Lab v0.1.0
  - ## Purpose
  - ## Provider contract
  - ## Hard isolation
  - ## Registered research objectives
  - ## Dry plan
  - ## Explicit run
  - ## Intended workflow
  - ## First use in Crisis Lab

### [docs/research/README.md](../../docs/research/README.md)

- SHA-256: ef23e9313d12d1db99647fc787d95eff5c5fed69310d6c9b089eb85a10fd7df4
- العناوين:
  - # YATL Research

### [docs/research/research-intake/AF-03A-SOURCE-UNBLOCK-SPRINT-v0.1.0.md](../../docs/research/research-intake/AF-03A-SOURCE-UNBLOCK-SPRINT-v0.1.0.md)

- SHA-256: aa06004fa16d1ffa8541ad221490be76d0e50a548ebf602fcb7474bee5e3ac58
- العناوين:
  - # AF-03A — Source Unblock Sprint — Closeout v0.1.0
  - ## Decision summary
  - ## RIE-CAND-0011 — remains blocked
  - ## RIE-CAND-0022 — remains blocked
  - ## RIE-CAND-0027 — unblocked at method level
  - ### Exact source estimator
  - ### Exact source scaling
  - ### Source real-time construction
  - ### What this does and does not unblock
  - ## Queue consequence
  - ## Evidence and safety state

### [docs/research/research-intake/README.md](../../docs/research/research-intake/README.md)

- SHA-256: ccf9b2e5f0ae0b6bec1e423cc7a2cc0e2d26b2b03ffc1e50244f75293afddfb4
- العناوين:
  - # YATL Research Intake Engine (RIE)
  - ## RIE-001 — Candidate Registry
  - ## Source tiers
  - ## Deduplication
  - ## Status lifecycle
  - ## Isolation
  - ## RIE-003 — Reproduction packets

### [docs/research/research-intake/RIE-002-RESEARCH-SWEEP-001.md](../../docs/research/research-intake/RIE-002-RESEARCH-SWEEP-001.md)

- SHA-256: 025c9b6610c88571d8b2ec078dfcecc3f913a43f7210db8a4b1ba7ec27c73af4
- العناوين:
  - # RIE-002 — English/Chinese Research Sweep #001
  - ## Scope
  - ## Candidate allocation
  - ## Next gate — RIE-003

### [docs/research/research-intake/RIE-004-GEN2-RISK-REGIME-SWEEP.md](../../docs/research/research-intake/RIE-004-GEN2-RISK-REGIME-SWEEP.md)

- SHA-256: 10194fb4f5a43feeacb231ea155c551136b36a47c47ffc6c828d34cc23edbeda
- العناوين:
  - # RIE-004 — Generation-2 Risk/Regime Literature Sweep
  - ## Core finding from literature
  - ## Priority lanes
  - ### Lane A — simple exposure control
  - ### Lane B — panic/crash protection
  - ### Lane C — explicit regime models
  - ### Lane D — alternative momentum timing
  - ## Contradictory / falsification sources retained
  - ## Generation-2 ordering
  - ## Safety / evidence boundary

### [docs/research/research-intake/RIE-005-GEN2-METHOD-EXTRACTION-STATUS.md](../../docs/research/research-intake/RIE-005-GEN2-METHOD-EXTRACTION-STATUS.md)

- SHA-256: 85cd7cf02c1ed6e3c9962d8e0c06851cd125cfdc374fec22f21099327b586d2a
- العناوين:
  - # RIE-005 — Generation-2 Method Extraction Status
  - ## Current queue state
  - ## RIE-CAND-0027 exact-method finding
  - ## YATL boundary for 0027
  - ## Queue consequence
  - ## GEN2-003 preregistration
  - ## GEN2-003 canonical outcome
  - ## Next allowed action
  - ## RIE-CAND-0028 source/method assessment closeout — 2026-12-04

### [docs/research/research-intake/RIE-005-GEN2-REPRODUCTION-QUEUE.md](../../docs/research/research-intake/RIE-005-GEN2-REPRODUCTION-QUEUE.md)

- SHA-256: 13ebec458af6faad89589c8388964c10a07dcbfc32e06bf3efe7549c90a8eaa9
- العناوين:
  - # RIE-005 — Generation-2 Reproduction Queue
  - ## Queue A — simple / deterministic first
  - ## Queue B — complexity only after Queue A evidence
  - ## Reproduction gate for every candidate
  - ## Availability skip rule
  - ## Combination lock
  - ## Evidence boundary

### [docs/research/research-intake/RIE-CAND-0028-METHOD-ASSESSMENT-ADDENDUM-2026-12-04.md](../../docs/research/research-intake/RIE-CAND-0028-METHOD-ASSESSMENT-ADDENDUM-2026-12-04.md)

- SHA-256: 0435a133a4fed7de5b3719967a3e9162f93b4ba5ea59678160a057490ceb943e
- العناوين:
  - # RIE-CAND-0028 — Method Assessment Addendum 2026-12-04
  - ## 1. Work completed
  - ## 2. Additional methodological findings
  - ### 2.1 Filtering, not smoothing, for any causal decision
  - ### 2.2 State labels are not intrinsically named
  - ### 2.3 EM local optima and degenerate fits
  - ### 2.4 State-count testing needs calibration scrutiny
  - ### 2.5 Regime detection is not proof of trading edge
  - ### 2.6 Clarification on likelihood-ratio calibration
  - ### 2.7 More states do not necessarily mean more economic regimes
  - ## 3. Source-to-YATL decision
  - ## 4. Required adaptation-design packet
  - ## 5. Evidence and authorization boundary
  - ## 6. Next authorized action
  - ## 7. References reviewed

### [docs/STATUS.md](../../docs/STATUS.md)

- SHA-256: b964a263a5ac02fda1bbdc6502c3363b6bd81f066df40f22dc3700724cf27785
- العناوين:
  - # P0 status — 2026-09-07
  - ## Enforced boundaries
  - ## Limits and next steps
  - ## Project position reconciliation — 2026-09-07
  - ## P0 closure evidence — 2026-09-09 (supersedes earlier current-status sections)
  - ## P1-001 evidence — 2026-09-09
  - ## P1-002 evidence — 2026-09-09
  - ## P1-003 evidence — 2026-09-09
  - ## P1-004 evidence — 2026-09-09
  - ## P1-005 evidence — 2026-09-09
  - ## P1-006 evidence — 2026-09-09
  - ## P1-007 evidence — 2026-09-09
  - ## P1-008 evidence — 2026-09-09
  - ## P1-009 evidence — 2026-09-09
  - ## P1-010 final audit — 2026-09-09
  - ## P2-001 evidence — 2026-09-09
  - ## P2-002 evidence — 2026-09-09
  - ## P2-003 evidence — 2026-09-09
  - ## P2-004 evidence — 2026-09-09
  - ## P2-005 evidence — 2026-09-09
  - ## P2-006 evidence — 2026-09-10
  - ## P2-007 evidence — 2026-09-10
  - ## P2-008 evidence — 2026-09-10
  - ## P2-009 evidence — 2026-09-10
  - ## P2-010 final acceptance evidence — 2026-09-10
  - ## P3 planning baseline — 2026-09-10
  - ## P3-001 evidence — 2026-09-10
  - ## P3-002 evidence — 2026-09-10
  - ## P3-003 evidence — 2026-09-11
  - ## P3-004 evidence — 2026-09-11

### [infra/cloudflare/yatl-coordinator/README.md](../../infra/cloudflare/yatl-coordinator/README.md)

- SHA-256: 9ef6e4c72e5f9fb6ff4c55203c67ea8c7f09465ee156ea08aba9664b95cd8e07
- العناوين:
  - # YATL Distributed Coordinator — Cloudflare
  - ## Components
  - ## Security model
  - ## Deployment outline

### [README.md](../../README.md)

- SHA-256: 0167d985893f8ac7c6551408d5820fe5eb1e80081c245ecb066ba906217fe1bf
- العناوين:
  - # Yahya AI Trading Lab
  - ## شروع در PowerShell
  - ## محدوده این نسخه
  - ## مسیر بعدی
  - ## تمرین دستی و قابل‌تکرار Paper
  - ## خواندن امن حساب Spot Testnet
  - ## وضعیت P1
  - ## P3-004 — Frozen research configuration
  - ## P3-005 — Trend-pullback research candidate
  - ## P3-006 — Range-breakout research candidate
  - ## P3-007 — Signal lifecycle and P2 paper adapter
  - ## P3-008 — Evaluation and anti-overfitting protocol
  - ## P3-009 — Accepted public-data candidate runs
  - ## P3-010 — Final deterministic audit
  - ## P4-001 — Independent risk contract
  - ## P4-002 — Exact loss-budget position sizing
  - ## P4-003 — Cash, notional and exposure limits
  - ## P4-004 — Point-in-time portfolio/session state
  - ## P4-005 — Protective-level and post-cost gate
  - ## P4-006 — Loss and drawdown circuit breakers
  - ## P4-007 — Fail-closed Kill Switch state machine
  - ## P4-008 — Guarded P3-to-P2 Paper adapter
  - ## P4-009 — Deterministic adversarial scenario matrix
  - ## P4-010 — Independent final P4 audit
  - ## P5-001 — Local Paper execution contract
  - ## P5-002 — Transactional local Paper intent journal
  - ## P5-003 — Local Paper order state machine
  - ## P5-004 — Accepted P2 fill and cost integration
  - ## P5-005 — Atomic fill and portfolio projection
