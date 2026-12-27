# PostgreSQL Indexing Notes
PostgreSQL B-tree indexes speed up equality and range queries on large tables.
When queries filter on multiple columns, column order in a composite index matters.
For full-text search, GIN indexes outperform B-tree indexes.
Always verify query plans with EXPLAIN ANALYZE before adding an index in production.
