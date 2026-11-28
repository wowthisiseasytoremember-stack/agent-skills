---
name: bespoke-design-audit
description: Audit and refine a website for distinctive, authored visual design and agency-quality craftsmanship. Use when asked to identify amateur or template tells, evaluate design polish, or improve an existing site without feature creep.
---

# Bespoke design audit

**Authored design, professional execution, and minimal maintenance — in that order of creative preference, with correctness and accessibility as non-negotiable foundations.**

## Principle
An 8/10 bespoke website is preferable to a 10/10 template. Optimize distinctiveness and execution separately. Clean up craftsmanship, not character. A strong site should feel as though its designer understood the particular business, not merely changed a theme's colors. Do not equate expensive-looking with luxury styling, minimalism, or complexity.

Originality never excuses broken fundamentals: legibility, truthful content, accessibility, functional navigation and visitor tasks. Bespoke does not require unusual type, illustration, animation or visual complexity. A quiet site can be distinctive. The goal is a good site for this specific business, not maximum visual novelty.

## Companion execution playbook
For authorized design/build/refinement work, read [PLAYBOOK.md](PLAYBOOK.md): positive professional-make techniques, impact/effort tiers, proportional tool choices and owner handoff. A diagnostic-only audit that does not propose corrections can omit it. Before proposing any correction, load the companion and ground the correction in both observed evidence and the applicable playbook principle (or explicitly explain a justified project-specific exception). Apply outcomes, not mandatory technique quotas. Project scope, existing infrastructure, accessibility/correctness gates and this skill take precedence.

## Choose scope and depth
- **Quick:** Focused first-screen/mobile review, top 1–3 existing visitor tasks, logo-swap test, obvious visual defects, essential contact/link/form behavior, major accessibility risks. Typically 30–90 minutes for a human reviewer; adapt to actual tools, evidence and task size. No minimum time or screenshot quota for a narrow fix.
- **Full:** Relevant catalog, all important routes/states, responsive behavior and independent technical QA. Use for comprehensive audits, release readiness or materially risky design changes.
- **Targeted recheck:** Validate only changed surfaces, relevant regression paths and unresolved high-risk findings. Reuse valid baseline evidence instead of restarting the entire audit.

Identify the audience, purpose, existing constraints, maintenance burden and intended visitor outcomes. Explicitly exclude surfaces not in scope or not present by design. No commerce/booking/forms/accounts are required merely because they appear in this skill. Work in the existing project workflow; do not create parallel registries, approval systems or mandatory new tooling.

## Workflow: inspect → understand → act → validate → report
1. **Ground truth:** Identify the public URL, deployed revision/source, actual routes and screenshots. Documentation is context, not proof. Use existing browser/test tooling and current user-supplied captures. If a source cannot be tied to production, label it a candidate. Inspect before changing.
2. **Evidence:** For a broad audit, capture 375, 768 and 1440 CSS px plus actual layout breakpoints (including just below/above risky transitions). Add 320, 390, 430, 1024, 1920 or other widths where relevant. Test 320 CSS px reflow (equivalent to a 1280 CSS px starting viewport at 400% zoom) and 200% text/zoom behavior when applicable. Use actual Safari/iOS or WebKit when relevant; distinguish emulator evidence from real-device evidence. See evidence protocol below.
3. **Understand identity:** Inventory authentic assets, meaningful motifs, brand-specific devices and intentional layout decisions. Record an explicit **do not change** list with reasons. Audit for aesthetic bias: would the proposed change help this business, or merely impose the auditor's preferred style? Benchmark independently chosen bespoke examples only when useful: comparable audience, business scale or design problem; cross-sector examples and competitors are allowed for insight, never copying. Usually 2–3 examples suffice. Extract transferable principles, not layouts, assets or brand identity.
4. **Evaluate:** Apply only relevant catalog checks; assign disposition, severity, confidence and evidence. A present feature is not necessarily effective; an absent optional feature is not necessarily a defect. Document why successful implementation works; do not churn it. Test behavior directly rather than inferring it from static screenshots.
5. **Act:** Before prescribing corrections, load [PLAYBOOK.md](PLAYBOOK.md). Its tiers classify available techniques; this audit ranks project findings; the punch list is their intersection, ordered by the audit ranking. Rank actionable findings by impact, effort, risk, dependencies and reversibility. Fix the highest-leverage authorized issues in isolated commits/worktrees; preserve original assets and dirty work. Use existing agent/repo authorization and release rules; do not demand fresh permission for already-authorized reversible work. Avoid new dependencies or features without clear benefit. If blocked, record exact handoff and continue independent lanes.
6. **Validate and close:** Render before/after at relevant widths; independently test affected behavior, accessibility and performance. Revert changes that diminish character without solving a substantive problem. Follow existing release gates; distinguish verified preview, merged code and production deployment. Do not claim live changes without verification.

## Evidence protocol
Scale capture effort to risk and mode. For each meaningful observation record a stable evidence ID, URL/route, capture time, viewport in CSS px, browser/device, revision when known, screenshot or DOM/selector/test output, and whether it is live or local. Record browser version, DPR and tool version when reproducibility or visual comparison requires them; record unknowns rather than guessing. Use full-page captures for pacing and native-scale captures for detail. For interactive claims, test focus, hover, active, menu, disclosure, error and other relevant states. A screenshot alone does not prove interaction behavior, accessible names or timing.

For full or performance-sensitive audits, check as relevant: anonymous/authenticated roles (only where present); consent state (shown and dismissed if present); first load and repeat load; lazy images while scrolling; font loading/fallback and layout shift; orientation and safe areas; keyboard and zoom. Full-page screenshots may trigger lazy loading and conceal initial-load defects. Record throttling/cache conditions for performance comparisons. Prefer matching live/build baselines captured before edits; historical releases/archives are supplementary and must be dated, not treated as current. Redact secrets or private customer data in evidence. Keep original assets and screenshots; document asset provenance/crop changes, with a manifest for significant asset work.

If browser or source access is missing, complete the verifiable parts, label unavailable checks, and hand off exact capture steps. Do not generate substitutes for evidence or assign a precise overall score from incomplete coverage without labeling its provisional nature.

## Finding classification
- **WORKING:** Implemented effectively and supported by evidence; preserve.
- **PRESENT BUT WEAK:** Works but design/execution is materially improvable.
- **PRESENT BUT RISKY:** Appears to work but presents an accessibility, privacy, truth, legal or reliability risk; distinguish observed hazard from unverified compliance question.
- **BROKEN:** Fails the expected behavior or requirement.
- **ABSENT:** Relevant item not present; distinguish required gap from optional opportunity.
- **INTENTIONALLY OMITTED:** Owner brief, explicit scope or documented design rationale supports the omission. Never infer intent solely from absence.
- **NOT APPLICABLE:** Surface/check is outside the actual site purpose or scope; state why.
- **UNVERIFIED:** Insufficient evidence; specify what would establish it.

**Severity** (for actionable findings): BLOCKER = core task unusable, serious harm, major release-blocking defect or explicit gate; HIGH = materially harms a key visitor task, accessibility, trust or prominent design quality; MEDIUM = meaningful but noncritical quality issue; COSMETIC = minor detail. A visually conspicuous defect can be high even when functionality works; justify impact.

**Confidence:** CONFIRMED = direct evidence supports the claim; LIKELY = credible evidence suggests it, but verification incomplete; UNVERIFIED = hypothesis or missing evidence. Do not present hypotheses as fixed defects. Score severity and confidence independently.

**Stopping rule:** Close the scoped implementation pass when confirmed blockers and high-severity findings are resolved or explicitly accepted/deferred by the appropriate authority, acceptance checks pass, and remaining items have rationale/owners as needed. Never silently waive mandatory release gates. Continue independent work when one lane is blocked. Do not chase cosmetic polish indefinitely; batch or stop when marginal benefit is low. If the task is audit-only, deliver findings without pretending to resolve them.

## Review catalog: amateur and template tells
C = primarily craftsmanship; D = primarily distinctiveness. Tags indicate the main scoring dimension, not exclusive ownership; technical/visitor outcomes remain separate gates.

| Area | Axis | Inspect / potential tells | Better execution |
|---|---|---|---|
| Identity | D | Logo-swap test: would another business look plausible with just logo and photo substitutions? Generic motifs; interchangeable color palette; stock imagery | Extract character from actual place, objects, people, signs, history, craft; develop a few recurring, meaningful visual devices |
| Composition | D | Repeated eyebrow/headline/copy/button stacks; equal-weight sections; predictable feature grids; indiscriminate cards; symmetry without reason | Establish focal point, vary scale and section composition, use intentional asymmetry and editorial rhythm |
| Grid | C | Unrelated left edges, inconsistent gutters, unbalanced containers, arbitrary breakpoints | Deliberate alignment axes and optical corrections; test across widths |
| Typography | C | Uncontrolled line breaks, orphaned words, inconsistent tracking/leading, excessive all caps, tiny text, too many weights, synthetic bold, fallback glyphs | Purposeful type roles, optical spacing, readable measures, resilient wrapping, language support, real font weights |
| Spacing | C | Accidental dead space, crowded elements, identical padding across unrelated sections, empty space without hierarchy | Define spacing relationships; vary density deliberately; measure at actual viewports |
| Photography | D | Unintentional crop, off-center subject, inconsistent exposure/white balance, stretched image, stock photos masquerading as real business, text obscures subject | Curate real assets, art-direct crops per viewport, preserve truth and originals; use appropriate aspect ratios and responsive formats |
| Color | D | Unmotivated accent colors, weak contrast, generic gradients, overused brand colors | Restrained purposeful palette, context-specific accent, measured contrast, preserve unusual successful color relationships |
| Shape/depth | C | Ubiquitous rounded corners, pills, blur, glass, drop shadows, borders and badges | Use each treatment only with a visual or functional reason; do not ban deliberate stylistic choices |
| Iconography | C | Emoji fallback, mixed stroke weights, misaligned baselines, wrong affordance, random icon families | Consistent currentColor SVGs with context-appropriate shapes and stable sizing; decorative icons hidden from assistive tech when labels exist |
| Detail | C | Inconsistent rules, underline offsets, alignment, punctuation, numbers, caption treatments | Optical review at native resolution; standardize minor tokens while preserving intentional variation |
| Motion | C | Gratuitous entry effects, scroll hijack, delayed controls, hover animations on static objects, conflicting easing | Quiet state feedback, coherent timing, reduced motion, no movement without purpose |
| Responsive | C | Desktop layout merely shrunk, sticky header steals space, overflowing labels, clipped safe areas, incorrect image crops | Art-direct mobile and tablet; test safe areas, orientation, zoom/reflow, intermediate widths, anchors and touch controls |
| Interaction | C | Ambiguous link/button styles, missing focus, poor touch targets, inaccessible disclosure, broken links, layout jumps | Verify actual links, keyboard, hover/focus/active/disabled states, menus and disclosures; no decorative controls |
| Copy | D | Generic corporate prose, repeated claims, invented testimonials, keyword stuffing, excess CTAs, outdated information | Specific truthful voice; one job per section; factual claims and meaningful concise labels |
| Finish | C | Default favicon, generic 404, weak social card, broken assets, slow fonts, missing dimensions, unverified metadata | Test branded ancillary surfaces and loading; responsive media, stable layout, useful title and metadata |
| First-screen clarity | C | Vague slogan, mood image obscures identity, unclear next step | Specific business proposition and practical next action visible early; informal five-second recall check where useful, not a substitute for user testing |
| Proof & trust | D | Unverifiable claims, stock assets presented as real work, misleading awards or reviews, essential business facts hidden | Authentic permissioned photos/reviews, accurate contact/location/hours where relevant; named people/faces only if appropriate and authorized; never require testimonials |
| Forms & contact | C | Unlabeled fields, inaccessible validation, no success/error feedback, unusable phone links | Test existing contact paths; labeled fields and clear error/recovery/success states if forms exist; mailto can suffice for simple sites; no new form requirement |
| Content accuracy | C | Stale hours, seasonal claims, obsolete pricing/services, broken references | Verify current facts with authoritative sources/owner; mark unresolved facts, avoid invented data or maintenance-heavy promises |
| Legal & provenance | C | Unlicensed assets, missing required disclosures, inappropriate tracking or consent handling | Verify licenses and relevant requirements; report risks/unknowns, not blanket legal conclusions. No unnecessary tracking or consent banner |
| Navigation & wayfinding | C | Clever labels obscure destinations, orphaned pages, current location unclear, broken mobile menu/focus | Clear labels and hierarchy; current-page state where useful; keyboard-safe navigation/disclosures; no new pages merely for symmetry |
| States & recovery | C | Generic or broken 404, unhelpful error, loading or empty states on existing surfaces | Helpful brand-consistent recovery; test relevant states without inventing app surfaces |

A tell is a diagnostic question, not an automatic ban. Templates can be well designed; bespoke sites can have conventional patterns where justified. Do not add ornament just to appear custom. Do not erase culturally grounded or unusual choices merely to satisfy a grid.

## Scoring rubric (judgment, not measurement)
Report distinctiveness and craft separately, with 1–3 specific evidence anchors for each and limitations. Interpolate between anchors; favor ranges when evidence is partial. Do not average away weak originality, and do not force a single composite score. If an external reporting system requires one number, identify its aggregation method; the lower score may be used as a conservative floor, explicitly labeled, not as the design verdict.

| Score | Craft | Distinctiveness |
|---|---|---|
| 1–3 | Broken or incoherent basics; major layout, legibility or task failures | Generic/interchangeable identity; little credible evidence of business-specific authorship |
| 5 | Functional basic presentation with noticeable inconsistencies or default seams | Some recognizable branding, but composition and voice remain largely interchangeable |
| 8 | Deliberate alignment, type, spacing and states on tested widths; resilient wrapping; few distracting seams | Multiple coherent business-specific decisions in imagery, voice, composition or motifs; meaningful logo-swap resistance |
| 10 | Exceptional, consistent execution throughout tested scope; no material unresolved craft defects, including relevant states | Exceptional authored identity that is unmistakably this business; originality serves purpose rather than novelty |

Record visitor task success and technical release gates separately. A high distinctiveness score cannot excuse accessibility, correctness or functionality failures. If implementing, report before/after using the same rubric and comparable evidence; do not claim numerical improvement without a defensible basis.

## Separate technical QA
Check WCAG 2.2 AA where relevant (automated and manual checks; do not claim conformance without sufficient testing), keyboard navigation, focus visibility, target sizes, text contrast, zoom/reflow, reduced motion, alt text, accessible names, headings, language metadata, performance, responsive images, font fallbacks and layout stability. Practical thresholds:
- Normal text contrast at least 4.5:1; large text at least 3:1; relevant non-text UI contrast 3:1, subject to applicable WCAG exceptions. Measure actual rendered colors, including overlays.
- WCAG 2.2 AA target size 24×24 CSS px or applicable spacing/other exceptions; aim for 44×44 on primary touch controls where feasible.
- Body text around 16 CSS px or larger and reading measure around 45–75 characters are starting heuristics, not blanket conformance rules. Smaller labels or shorter editorial lines may be intentional and readable. Verify resizing/reflow instead of enforcing arbitrary style rules.
- Honor reduced-motion preferences for nonessential animation, define suitable font loading strategy, reserve image dimensions/aspect ratio, test visible fallback and layout shifts. Avoid changing a working loading strategy just to satisfy a property checklist.
- For local storefronts, verify business name/address/phone/hours, directions and phone links, canonical/indexability, sitemap/robots where applicable, appropriate structured data and search listing consistency. Never guarantee ranking. Search/discovery is separate from the visual score. Avoid adding accounts, commerce, tracking or ongoing content operations when unnecessary.

Use existing tools first. For performance-sensitive/full review, distinguish lab from field data; target good Core Web Vitals where applicable and measurable. No invented test receipts or compliance claims.

## Output contract
Scale report to scope. For a quick review, compact prose/table is enough; a full audit uses the following sections:
- Objective, identity thesis, scope, assumptions, out-of-scope items, live/source revision and evidence index.
- **Do not change:** specific successful choices and reasons; highest-risk element not to break.
- Findings: ID, screen/selector, axis, evidence ID, disposition, severity, confidence, impact, effort (S/M/L or range with assumptions), correction, acceptance test. Group related symptoms to avoid duplicate work.
- Separate craft and distinctiveness judgments, each with evidence; visitor outcomes and technical gates separately.
- Prioritized reversible implementation plan, before/after references and test receipts when implemented. One highest-leverage next action; execute it if authorized.
- Untested/unknown areas: surface, reason, risk, verification step; identify actual blockers and deployment state. For full audits use a compact table.
- Plain-language owner-facing summary for a client handoff; distinguish observations from recommendations. Do not require a separate report for a tiny patch or repeat information in multiple artifacts.

## Acceptance
A business owner should recognize something made specifically for their business. The logo-swap test should fail for the right reasons. The interface should be coherent, legible, truthful, and pleasant at actual device sizes. Preserve character and successful intentional eccentricity; no gratuitous features or fabricated evidence. The reusable standard supplements project-specific constraints, not replaces them.
