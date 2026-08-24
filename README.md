# Hannah Chun — Personal Website + RAG Target

A modern personal portfolio with a machine-readable knowledge layer for retrieval-augmented generation (RAG).

## Structure
- `index.html` — human-facing website
- `styles.css` — design
- `script.js` — interactions
- `llms.txt` — machine-oriented site map
- `rag/chunks.jsonl` — **primary RAG ingestion target**
- `rag/documents/` — source documents
- `rag/manifest.json` — machine-readable index
- `rag/schema.json` — chunk schema

## GitHub Pages
Create a repository, upload these files, then enable **Settings → Pages → Deploy from a branch → main → root**. Replace the placeholder canonical URL in `rag/manifest.json` after deployment.

## RAG
Embed the `text` field of each JSONL record and retain its metadata.
