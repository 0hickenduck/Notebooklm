---
description: Generate 3 "Deep Context" reading prompts (Hologram, Scalpel, Mirror) for a specific book, translated to Chinese and saved as separate files.
---

# Deep Reading Workflow (Per-Book, Sectioned Execution)

> **Input**: one book (full text or large excerpt).
> **Fixed assets**: three static prompts
> – `PROMPT_SECTION_1` (Contextual Hologram)
> – `PROMPT_SECTION_2` (Critical Scalpel)
> – `PROMPT_SECTION_3` (Socratic Mirror)

All three prompts are read **exactly as written**, no runtime editing.

---

## Section 1 – Artifacts & Input Contract

1. **Input**

   * `BOOK_CONTENT`: raw text of the book (any length the system can handle).

2. **Static Prompts** (located in `d:\VibeCoding\Notebooklm\prompts\`)

   * `PROMPT_SECTION_1`: `01_Contextual_Hologram.md`
   * `PROMPT_SECTION_2`: `02_Critical_Scalpel.md`
   * `PROMPT_SECTION_3`: `03_Socratic_Mirror.md`
   * These prompts:

     * Are not modified per book.
     * Do not depend on each other.
     * Assume only `BOOK_CONTENT` plus their own text.

3. **Outputs (files, not shared memory)**

   * `SECTION_1_OUTPUT.md`
   * `SECTION_2_OUTPUT.md`
   * `SECTION_3_OUTPUT.md`
   * Each file is **self-contained**; no “see previous section” assumptions.

---

## Section 2 – Execution Flow (Per Book)

For **each book**, run the following steps in order.
Model state is not reused across sections; only the book is shared.

1. **Section 1 Run**

   * Create a fresh model session.
   * Provide as input:

     * `BOOK_CONTENT`
     * `PROMPT_SECTION_1`
   * Let the model generate the full Section 1 content.
   * Save the raw model output as `SECTION_1_OUTPUT.md`.
   * Discard this model session (no hidden reuse of its internal state).

2. **Section 2 Run**

   * Create a new, fresh model session.
   * Provide as input:

     * `BOOK_CONTENT`
     * `PROMPT_SECTION_2`
   * Let the model generate the full Section 2 content.
   * Save the raw model output as `SECTION_2_OUTPUT.md`.
   * Discard this model session.

3. **Section 3 Run**

   * Create another new, fresh model session.
   * Provide as input:

     * `BOOK_CONTENT`
     * `PROMPT_SECTION_3`
   * Let the model generate the full Section 3 content.
   * Save the raw model output as `SECTION_3_OUTPUT.md`.
   * Discard this model session.

4. **No Cross-Section Memory**

   * `SECTION_1_OUTPUT.md` is **not** provided as context to Section 2 or 3.
   * `SECTION_2_OUTPUT.md` is **not** provided as context to Section 3.
   * Any later integration step (if it exists) reads these three files from disk, **not** from model memory.