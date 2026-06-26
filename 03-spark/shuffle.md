# Spark shuffle (wide vs narrow)   ·   03-spark

**Source:** Learning Journal — Spark Programming in Python (Udemy)
**Date:** 2026-06-26 · **Confidence:** 2/5

## In my words (3-5 lines, no copy-paste)
A narrow transformation (map, filter) needs only one parent partition per child partition — no data moves between executors. A wide transformation (groupBy, join, distinct) needs rows with the same key to land together, so Spark **shuffles**: writes data to disk, sends it across the network, and re-reads it. That's the most expensive thing Spark does.

## Key mechanism / why it works
Shuffle = a stage boundary. Spark splits the DAG into stages at each wide transformation; the shuffle is the hand-off between stages. Data is hash-partitioned by key into shuffle files, then fetched by the next stage. Network + disk I/O = slow.

## Gotcha / common mistake
Data **skew**: one key has way more rows -> one task does all the work while others idle. Fix with salting, or let AQE (Adaptive Query Execution) handle skew joins. Also: a `groupByKey` shuffles raw values; prefer `reduceByKey`/built-in aggregations that pre-aggregate before the shuffle.

## Tiny example or command
```python
df.groupBy("account_id").count()   # WIDE -> shuffle
df.filter(df.amount > 0)           # NARROW -> no shuffle
df.explain(True)                   # look for 'Exchange' = a shuffle
```

## Recall prompt (what I MUST be able to explain on +3/+7/+30)
> Why is a shuffle expensive, which operations cause one, and 3 ways to reduce/handle it?

Revision: learned [2026-06-26] · +3 [ ] · +7 [ ] · +30 [ ]
