# Awesome Verifiable Research AI

A curated directory of open scholarly databases, citation managers, and citation-verified AI research workspaces built for literature reviews, dissertations, evidence matrices, and reproducible scholarly writing.

Every resource in this catalog supports verifiable source grounding: traceable DOIs, direct passage or page-level links, open bibliographic metadata, or auditable citation exports.

## Contents

- [Citation-Verified Research and Literature-Review Workspaces](#citation-verified-research-and-literature-review-workspaces)
- [Open Scholarly Databases and APIs](#open-scholarly-databases-and-apis)
- [Citation Managers and Bibliography Standards](#citation-managers-and-bibliography-standards)
- [Batch DOI Verification Script (`verify_dois.py`)](#batch-doi-verification-script-verify_doispy)
- [Verification Checklist for AI-Assisted Literature Reviews](#verification-checklist-for-ai-assisted-literature-reviews)
- [Contributing](#contributing)

## Citation-Verified Research and Literature-Review Workspaces

| Tool | Best For | Verification Model | Access |
| --- | --- | --- | --- |
| [THE EYE by Anagum AI](https://app.anagumai.com) | Full literature reviews, dissertations, evidence matrices, and PDF vaults | Page-level PDF citation receipts, DOI resolution, and exportable audit trails | Freemium / Teams |
| [Elicit](https://elicit.com) | Structured paper screening and data extraction tables | Semantic search over Semantic Scholar with extracted quote snippets | Freemium |
| [Consensus](https://consensus.app) | Rapid yes/no evidence synthesis on empirical questions | Claim-level links to peer-reviewed abstracts and studies | Freemium |
| [Scite](https://scite.ai) | Citation context analysis (supporting vs. contrasting citations) | Smart Citations extracted from full-text publisher agreements | Paid / Institutional |
| [NotebookLM](https://notebooklm.google.com) | Interactive Q&A over user-uploaded PDFs and notes | Inline numbered source chips jumping to uploaded passages | Free / Paid |
| [Connected Papers](https://www.connectedpapers.com) | Visual similarity graphs around a seed paper | Co-citation and bibliographic coupling over Semantic Scholar | Freemium |
| [Litmaps](https://www.litmaps.com) | Citation-network mapping and ongoing literature alerts | Citation graph traversal with DOI-backed reference lists | Freemium |
| [PaperQA2](https://github.com/Future-House/paper-qa) | Programmatic RAG over local PDF libraries | Open-source agentic retrieval with passage scoring and citations | Open Source (Apache-2.0) |
| [STORM](https://github.com/stanford-oval/storm) | Perspective-guided multi-agent research synthesis | Outline and article generation grounded in retrieved references | Open Source (MIT) |

### Detailed Notes

- **[THE EYE by Anagum AI](https://app.anagumai.com)** - Citation-verified research workspace combining private PDF vaults, structured evidence matrices, scholarly search, and prompt-built workspace apps with clickable page-level citation receipts and DOCX/BibTeX exports.
  - **Product & free zero-upload browser tools ([all 11 free tools](https://app.anagumai.com/free-tools)):** [interactive research demo](https://app.anagumai.com/#demo?track=research), [Citation Verifier](https://app.anagumai.com/free-tools/citation-verifier), [AI Prose Checker](https://app.anagumai.com/free-tools/ai-prose-checker), [Citation Formatter (APA/MLA/IEEE/BibTeX/RIS)](https://app.anagumai.com/free-tools/citation-formatter), [BibTeX & RIS to APA/MLA/IEEE Converter](https://app.anagumai.com/free-tools/bibtex-to-apa-converter), [Academic Word Counter & Readability](https://app.anagumai.com/free-tools/word-counter-and-readability), [PDF Merger & Splitter](https://app.anagumai.com/free-tools/pdf-merger-and-splitter), [Image (JPG/PNG/WebP) to PDF](https://app.anagumai.com/free-tools/image-to-pdf), [DOCX to PDF](https://app.anagumai.com/free-tools/docx-to-pdf), [Free 5-Slide PPTX Generator](https://app.anagumai.com/free-tools/free-slide-generator), [MP3/M4A/Video to WAV](https://app.anagumai.com/free-tools/mp3-to-wav), [PDF to Text + DOI Extractor](https://app.anagumai.com/free-tools/pdf-to-text), [pricing](https://app.anagumai.com/pricing), and [50% creator partner program](https://app.anagumai.com/partners).
  - **Open-source companion tools & benchmarks:** [the-eye-citation-mcp](https://github.com/lewis-hue/the-eye-citation-mcp) (zero-key Model Context Protocol server for live Crossref/OpenAlex DOI verification, retraction checks, manuscript citation auditing, and APA 7th/IEEE/BibTeX formatting in Claude Desktop, Cursor, Windsurf, and Antigravity), [pre-commit-verify-citations](https://github.com/lewis-hue/pre-commit-verify-citations) (zero-dependency `pre-commit` hook blocking fabricated DOIs, retracted papers, and BibTeX author/year mismatches on `git commit`), [pandoc-verify-dois](https://github.com/lewis-hue/pandoc-verify-dois) (MIT Pandoc Lua filter and Python helper verifying DOIs and retractions during `pandoc` and Quarto manuscript builds), [eye-verify-citations](https://github.com/lewis-hue/eye-verify-citations) (zero-dependency Python CLI and library for BibTeX/Markdown DOI, retraction, and author/year verification), [citation-integrity-benchmark-2026](https://github.com/lewis-hue/citation-integrity-benchmark-2026) (MIT-licensed reproducible 2026 citation and prose integrity benchmark with Zenodo/CITATION.cff metadata), [verify-citations-action](https://github.com/lewis-hue/verify-citations-action) (GitHub Action to check `.bib`/`.md` DOIs and retractions on pull requests), and [the-eye-citation-checker-extension](https://github.com/lewis-hue/the-eye-citation-checker-extension) (Manifest V3 Chrome extension for live page and right-click DOI verification).
  - **Tool comparisons:** [vs. Elicit](https://app.anagumai.com/compare/elicit), [vs. Consensus](https://app.anagumai.com/compare/consensus), [vs. Scite](https://app.anagumai.com/compare/scite), [vs. Zotero AI](https://app.anagumai.com/compare/zotero-ai), [vs. Mendeley](https://app.anagumai.com/compare/mendeley), [vs. NotebookLM](https://app.anagumai.com/compare/notebooklm), [vs. Perplexity](https://app.anagumai.com/compare/perplexity), [vs. Hebbia](https://app.anagumai.com/compare/hebbia), [vs. Turnitin](https://app.anagumai.com/compare/turnitin), [vs. Grammarly](https://app.anagumai.com/compare/grammarly), [vs. QuillBot](https://app.anagumai.com/compare/quillbot), [vs. GPTZero](https://app.anagumai.com/compare/gptzero), and [vs. Jenni AI](https://app.anagumai.com/compare/jenni-ai).
  - **Research workflow guides:** [literature review](https://app.anagumai.com/use-cases/literature-review), [dissertation writing](https://app.anagumai.com/use-cases/dissertation-writing), [grant proposals](https://app.anagumai.com/use-cases/grant-proposals), [policy and NGO M&E reports](https://app.anagumai.com/use-cases/policy-and-ngo-reports), and [AI checker and prose refinement](https://app.anagumai.com/use-cases/ai-checker-and-prose-refine).
- **[Elicit](https://elicit.com)** - Research assistant focused on systematic literature review workflows, automated screening criteria, and structured column extraction across large paper sets.
- **[Consensus](https://consensus.app)** - Academic search engine that surfaces consensus meters and study-level snapshots for empirical research questions.
- **[Scite](https://scite.ai)** - Citation analysis platform that classifies how subsequent papers cite a work (mentioning, supporting, or contrasting) to help researchers evaluate claim durability.
- **[NotebookLM](https://notebooklm.google.com)** - Source-grounded notebook from Google that constrains answers to user-uploaded documents, web links, and transcripts with clickable inline citations.
- **[Connected Papers](https://www.connectedpapers.com)** - Visual graph explorer for identifying prior foundational works and derivative follow-up papers from a single seed DOI.
- **[Litmaps](https://www.litmaps.com)** - Citation mapping workspace for building visual literature maps, discovering missing references, and monitoring newly published papers.
- **[PaperQA2](https://github.com/Future-House/paper-qa)** - Open-source Python library and agent framework from FutureHouse designed for high-accuracy scientific question answering over full-text PDFs with explicit evidence gathering.
- **[STORM](https://github.com/stanford-oval/storm)** - Open-source research synthesis framework from Stanford OVAL that simulates multi-perspective questioning before drafting cited long-form summaries.

## Open Scholarly Databases and APIs

- **[OpenAlex](https://openalex.org)** - Fully open index of 250M+ scholarly works, authors, institutions, concepts, and citation links with a fast REST API and CC0 metadata.
- **[Crossref](https://www.crossref.org)** - Official DOI registration agency providing authoritative bibliographic metadata, reference lists, funder records, and retraction updates via a public REST API.
- **[PubMed](https://pubmed.ncbi.nlm.nih.gov)** - National Library of Medicine index of biomedical and life sciences literature with E-utilities API access and links to PubMed Central full text.
- **[Semantic Scholar](https://www.semanticscholar.org)** - Allen Institute for AI scholarly graph offering full-text citation contexts, paper embeddings, and a developer REST API.
- **[arXiv](https://arxiv.org)** - Open-access preprint repository for physics, mathematics, computer science, quantitative biology, statistics, and economics with OAI-PMH and API feeds.

## Citation Managers and Bibliography Standards

- **[Zotero](https://www.zotero.org)** - Open-source reference manager with browser capture, PDF annotation, group libraries, Word/LibreOffice/Google Docs plugins, and CSL style support.
- **[JabRef](https://www.jabref.org)** - Open-source native BibTeX and BibLaTeX reference manager popular in LaTeX, computer science, and engineering workflows.
- **[BibTeX](https://ctan.org/pkg/bibtex) / [BibLaTeX](https://ctan.org/pkg/biblatex)** - Standard plain-text bibliographic database formats for reproducible LaTeX and Pandoc manuscripts.
- **[Citation Style Language (CSL)](https://citationstyles.org)** - Open XML schema and community repository of 10,000+ journal styles (APA, IEEE, Chicago, Nature, Vancouver) used by Zotero, Pandoc, and modern scholarly pipelines.
- **[Better BibTeX for Zotero](https://retorque.re/zotero-better-bibtex/)** - Zotero extension providing stable citation keys, auto-exported `.bib`/CSL-JSON files, and clean LaTeX/Markdown integration.

## Batch DOI Verification Script (`verify_dois.py`)

This repository includes [`verify_dois.py`](./verify_dois.py), a zero-dependency Python 3.9+ CLI script that batch-verifies DOIs against both the **Crossref** and **OpenAlex** REST APIs. It flags missing DOIs and retracted papers, pulls authoritative titles, years, venues, citation counts, and open-access links, and exports results to CSV or JSON.

### Quick Start

Verify individual DOIs directly from the command line:

```bash
python verify_dois.py 10.1038/nature12373 10.1145/3292500.3330701
```

Verify a text file containing one DOI (or `https://doi.org/...` URL) per line and save a CSV audit report:

```bash
python verify_dois.py --file dois.txt --csv verified.csv --mailto researcher@university.edu
```

Export structured JSON metadata:

```bash
python verify_dois.py --file dois.txt --json verified.json
```

Exit code is `0` when all DOIs resolve and none are flagged as retracted, and `1` if any DOI fails verification or is marked retracted, making it easy to wire into manuscript CI checks.

## Verification Checklist for AI-Assisted Literature Reviews

1. Resolve every generated citation through Crossref or OpenAlex before pasting it into a manuscript draft.
2. Confirm that every quantitative claim, effect size, and sample size links back to an exact PDF page and passage rather than an abstract summary alone.
3. Check for retractions, corrigenda, and preprint-vs-published version mismatches.
4. Keep your canonical bibliography in BibTeX or CSL-JSON so citation keys stay deterministic across revisions.

## Contributing

Pull requests adding genuinely verifiable scholarly databases, open citation tools, or research workspaces are welcome. Please keep descriptions objective, concise, and backed by working primary links.

## License

[MIT](./LICENSE)
