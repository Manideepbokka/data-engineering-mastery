# data-engineering-mastery

Everything I learn on my way to becoming a Data Engineer — notes, code, and spaced repetition so I **don't forget Udemy content in 10 days**. One repo, one tracker, one daily commit.

## Folders (matches my 12-week DE plan)
| Folder | Topic | Main resource |
|---|---|---|
| `01-sql` | advanced SQL, window funcs, query plans | Udemy / Mode SQL |
| `02-data-modeling` | Kimball dimensional modeling, SCDs, warehouse | Kimball book |
| `03-spark` | PySpark + internals (shuffle, Catalyst, AQE) | Learning Journal (Udemy) |
| `04-formats-lakehouse` | Parquet, Delta Lake, Iceberg | docs |
| `05-airflow` | DAGs, idempotency, backfills | Marc Lamberti (Udemy) |
| `06-kafka-streaming` | Kafka internals + Spark Structured Streaming | Stephane Maarek (Udemy) |
| `07-aws` | AWS Data Engineer Associate cert | Maarek / Frank Kane (Udemy) |
| `08-data-quality` | Great Expectations, dbt tests, governance | dbt Learn / docs |
| `DDIA-notes` | one paragraph per DDIA chapter, my words | DDIA book |
| `projects` | end-to-end pipelines (the resume-makers) | — |

## How I take notes (low friction — 5 min, ugly is fine)
One markdown file per concept, e.g. `03-spark/shuffle.md`. Copy `NOTE_TEMPLATE.md`, fill 5 fields. Code snippets/scripts go in the same folder. Diagrams = **Mermaid** (renders on GitHub, no drawing tool).

The note is for my brain, not for show. The point is the **recall prompt** at the bottom — that's what I must be able to explain on day +3/+7/+30.

## The anti-forgetting system (1-3-7-30)
Watching a Udemy lesson once = forgotten in days. So every concept gets **re-explained from memory** +1, +3, +7, +30 days after I learn it. `revision.py` tracks it.

### Daily study-session loop
```bash
# 1. What concepts must I re-explain today? (close notes, say them out loud)
python3 revision.py

# 2. After re-explaining each from memory:
python3 revision.py done "Spark shuffle (wide vs narrow)"

# 3. Learn something new -> write its note -> log it:
python3 revision.py add "Catalyst optimizer" 03-spark

# 4. Commit (daily green square):
git add . && git commit -m "spark: shuffle + catalyst notes" && git push
```

A concept is **locked in** after 4 recall passes and stops appearing.

## Rule
If I can't re-explain a concept on its due day, I **reset its clock** (treat it as freshly learned). That's the system catching a weak memory before an interview does.

> Reusable: copy `revision.py` + an empty `concept_log.csv` (header: `concept,folder,date_learned,reviews_done`) into any future learning repo (e.g. `ai-mastery`).
