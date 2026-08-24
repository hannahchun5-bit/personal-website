# RAG Target

Primary ingestion target: `chunks.jsonl`. Each JSONL record is one retrieval unit. Embed `text` and retain all metadata for provenance.

Recommended pipeline: fetch JSONL → parse records → embed `text` → store metadata with vectors → retrieve top-k → generate only from retrieved content.
