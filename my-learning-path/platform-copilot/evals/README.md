# Golden set

`golden_set.jsonl` — one question per line. The two rows there are format examples; replace them in week 4.

| Field | Type | Meaning |
|---|---|---|
| `id` | str | Stable id (`q001`) — never reuse |
| `question` | str | As a real developer would ask it |
| `type` | `lookup` \| `multi_hop` \| `unanswerable` | Week 4 mix: 15 / 10 / 5 |
| `expected_sources` | list[str] | Corpus file paths that contain the answer (empty for unanswerable) |
| `key_facts` | list[str] | Facts a correct answer must contain |

Rules:
- Write questions before looking at what the system retrieves.
- Unanswerable questions pass only if the system says it doesn't know.
- Never edit a question to make the system pass. Add a new one instead.
