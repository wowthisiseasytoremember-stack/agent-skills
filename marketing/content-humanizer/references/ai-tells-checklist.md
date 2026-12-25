# Editorial Pattern Checklist

A reference for identifying weak or generic writing, regardless of authorship. Use during Mode 1 to audit content before editing. These signals are editorial heuristics, not a reliable AI-authorship detector. Do not infer authorship, deception, or provenance from wording, punctuation, rhythm, or a score.

Rate each material finding according to its effect on readers: critical, medium or minor. Severity is not established by the pattern alone.

---

## Category 1: Overused Vocabulary

These words can be useful search prompts for vague or inflated prose. Review each in context; technical vocabulary, established terminology, and intentional brand voice are legitimate uses. Frequency alone is not a defect.

### Red-flag verbs (overused)
| Word | Potential problem | Context-dependent alternative |
|---|---|---|
| delve / delve into | Pretentious filler | look at, dig into, explore, examine |
| leverage | Jargon for "use" | use, apply, put to work, capitalize on |
| foster | Formal filler | build, develop, encourage, create |
| facilitate | Bureaucratic filler | help, make easier, allow, support |
| navigate | Overused metaphor | handle, manage, work through, deal with |
| ensure | Empty guarantee | check that, make sure, verify |
| utilize | Formal for "use" | just say "use" |
| prioritize | Often redundant | just say what to do first |
| streamline | Vague improvement promise | be specific about what gets faster/easier |

### Red-flag adjectives (overused)
| Word | Potential problem | Context-dependent alternative |
|---|---|---|
| crucial / vital / pivotal | Overloaded intensifiers | just show why it matters |
| robust | Vague positive | specific: "handles X load," "covers Y cases" |
| comprehensive | Overpromise | specific: "covers the 5 most common..." |
| innovative | Meaningless | say what it actually does differently |
| holistic | Buzzword | say what it covers |
| seamless | Overused product adjective | describe the actual experience |
| cutting-edge | Dated marketing | say what's new or different specifically |
| dynamic | Filler adjective | usually just delete it |

### Red-flag nouns (overused)
| Word | Potential problem | Context-dependent alternative |
|---|---|---|
| landscape | Overused metaphor | "how X works today," "the state of X" |
| ecosystem | Overused for "industry" or "community" | be specific |
| framework | Often vague | name the specific framework or approach |
| paradigm | Academic filler | usually replaceable with "approach" or "way of thinking" |
| synergy | Corporate cliché | delete or replace with what actually happens |

---

## Category 2: Hedging and Qualification Patterns

Hedging is useful when uncertainty is real. Redundant qualification can dilute a clear claim; assess the context rather than the author's identity.

### Opening hedges (usually safe to cut)
- "It's important to note that..."
- "It's worth mentioning that..."
- "It should be noted that..."
- "Needless to say..."
- "It goes without saying..."
- "Of course, ..."
- "Naturally, ..."

### Mid-sentence hedges (examine each)
- "In many cases" / "In most instances" / "In certain scenarios"
- "Generally speaking," / "For the most part,"
- "This may vary depending on..."
- "Results may differ based on..."
- "While this isn't always the case..."

**Diagnostic:** If the hedge is protecting a claim that should just be a claim, cut the hedge and state the claim. If the hedge reflects genuine uncertainty, keep it — but make the uncertainty specific: "I don't have data for this, but based on [context]..."

### Vague authority claims (replace with specifics)
- "Studies show..." → identify and cite the actual study, including date and sample only when verified.
- "Research suggests..." → same — name the research
- "Many companies..." → name verified examples; do not invent interviews or firsthand experience.
- "Experts agree..." → name one expert
- "It has been shown that..." → by whom, when, where

---

## Category 3: Structural Patterns

### The SEEB paragraph (most common)
Pattern: Statement → Explanation → Example → Bridge to next topic
Repeated structure can make prose monotonous. Consistency may also be appropriate for instructions or reference material.

**Fix:** vary the structure if needed for comprehension; do not add artificial fragments just to change the pattern.

### Parallelism overload
Parallel structure aids comparisons and procedures; repetitive shapes can distract in narrative prose.

Find whether recurring list structure helps navigation or unnecessarily repeats information.

**Fix:** use lists when content is genuinely parallel; use prose when it reads more naturally.

### The summary conclusion
Some conclusions restate the introduction without adding useful information. "In this guide, we covered X, Y, and Z. By applying these strategies, you can achieve [thing from the intro]."

A useful conclusion may summarize for reference, state a supported implication, provide an appropriate next step, or simply stop.

### Symmetric section lengths
Uniform lengths may indicate mechanical allocation of space. Let the subject determine length, unless a consistent format helps the reader.

---

## Category 4: Punctuation and Formatting Tells

### Em-dash frequency 🟡
Review excessive or confusing interruptions in context. There is no defensible universal em-dash threshold or authorship inference.

For example, a sentence can accumulate clauses — one after another — until the main point becomes hard to find.

**Fix:** Keep punctuation that conveys meaning and cadence; revise confusing clauses or repeated patterns when that improves readability.

### Colon-then-list patterns 🟢
Repeated colon-introduced lists may interrupt narrative flow, but lists in instructions or reference sections often improve clarity.

### Excessive bold 🟢
A draft may bold every important-sounding phrase in a paragraph. **This results** in **too many** phrases being **highlighted for emphasis** when the emphasis **dilutes itself**.

Bold should be used sparingly — for the one thing that matters most in a section, not for three to five things per paragraph.

---

## Category 5: Tonal Tells

### False warmth 🟡
"We hope this guide has been helpful in your journey to..." 
"We trust that you've found valuable insights in..."
"It's our sincere hope that these strategies will empower you to..."

These phrases may sound formulaic when they do not add value. Remove or revise them only when inconsistent with the intended audience and voice.

### Emotional escalation without basis 🟡
A draft may start clinical and then, near the end, get unexpectedly warm and inspirational. "Now that you have these tools, you can transform your business and achieve your goals." The warmth wasn't earned by the preceding content.

### Artificial enthusiasm 🟢
"Exciting developments," "fascinating case study," "incredible opportunity" — may read as hollow when disconnected from content that earns those descriptors.

---

## Evidence-based review and action

Use counts to find passages for review, not to infer authorship or determine rewrite scope. Review rendered reader-facing text rather than counting template syntax, HTML, identifiers, quoted source text, code, or intentional repeated UI labels as prose.

For each finding record the exact passage, intended audience and purpose, observable problem, confidence, and smallest useful edit. Preserve facts, citations, material uncertainty, technical terms, accessibility labels and approved brand voice. Never invent experience, testimonials, quotations, anecdotes, statistics, sources or deliberate mistakes to make writing seem human. Never add artificial fragments or unusual punctuation solely to avoid detection.

- Critical: unsupported factual claim, deceptive authority, material ambiguity or broken instructions. Verify, correct or remove before approval.
- Medium: repetitive structure, generic copy or imprecise wording that demonstrably harms comprehension or fit. Edit the affected passages.
- Minor: subjective rhythm or formatting preference. Retain intentional style unless a change clearly helps.

Choose light edit, targeted revision or full rewrite according to the demonstrated impact and requested scope, not arbitrary signal totals. A high count alone never requires a rewrite. Compare the original and revision for meaning, evidence and voice. For sites, inspect actual rendered labels and error states; distinguish repeated necessary controls from redundant decoration.

A legacy automated score, if used, is a triage signal only. It is not a probability of AI generation, a quality guarantee, or a release gate.
