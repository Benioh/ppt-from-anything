---
style_id: lab-meeting-report
display_name: Lab Meeting Report
text_density: medium
detail_level: detailed
image_priority: low
diagram_priority: high
---

# Lab Meeting Report

## Snapshot
- Best for: weekly research updates, lab meeting presentations, experiment progress reviews, ablation summaries, method deep-dives, paper reading reports, milestone check-ins.
- Avoid for: premium launch decks, investor pitches, emotional documentary storytelling, photo-led narrative presentations, brand-heavy marketing slides.
- Audience fit: advisors, lab mates, research collaborators, engineers, graduate students, internal technical reviewers.
- One-line promise: a clear, rigorous, discussion-friendly academic deck optimized for methods, experiments, evidence, and next-step decisions.

## Deck Defaults
- Narrative tone: rigorous, calm, specific, analytical, discussion-oriented.
- Pacing: linear and cumulative; move from problem framing to method, then experiment evidence, then conclusions and open questions.
- Slide-count bias: 8 to 15 slides for a normal meeting update; allow slightly more when experiments or ablations are the main point.
- Core balance: diagrams, plots, and structured evidence lead; text provides context and interpretation rather than decoration.

## Visual Language
- Mood: academic, trustworthy, restrained, high-signal, work-in-progress but polished.
- Palette: white or very light neutral background, dark charcoal text, muted navy or teal accent, occasional secondary gray for supporting structure.
- Background treatment: bright and clean, with minimal visual texture; subtle section bands or light panels are acceptable, but the slide should remain mostly flat and readable.
- Typography feel: practical sans-serif, strong but not oversized headings, readable axis labels, readable annotation text, no decorative type.
- Spacing and grid: clear two-column or modular grid, consistent margins, aligned plot regions, enough whitespace to separate method from evidence.
- Shapes and depth: flat cards, thin borders, light dividers, soft shadows only when needed to separate charts or result blocks.

## Content Policy
- Title length: 4 to 10 words, explicit and informative.
- Subtitle usage: common; use for experiment setting, dataset, date, or one-line framing when helpful.
- Bullets per slide: usually 3 to 5.
- Bullet length: short clauses or compact full sentences; avoid dense prose paragraphs.
- Numbers and labels: precise, explicit, and readable; use exact metrics where they matter, but prefer callout blocks over raw number dumps.
- Caption policy: short explanatory captions are encouraged for figures, plots, and ablation panels.
- Text-to-image balance: roughly 55 percent text, diagrams, charts, and labels to 45 percent whitespace and structural layout; prioritize readable evidence over dramatic emptiness.

## Layout System
- Preferred layout 1: left-side problem or method bullets with right-side pipeline, system diagram, or conceptual figure.
- Preferred layout 2: one hero chart or result figure with two to three takeaway callouts underneath or beside it.
- Preferred layout 3: 2x2 aligned evidence grid for ablations, benchmarks, or case comparisons, with very short captions and consistent labeling.
- Preferred layout 4: conclusion slide with three takeaway blocks and one next-step or open-question block.

## Image And Diagram Policy
- Photo usage: low and functional; use only when the subject itself is visual evidence, such as dataset examples, qualitative outputs, failure cases, interface screenshots, or robotics/system photos.
- Diagram usage: primary visual mode; architectures, pipelines, experiment design, training flow, evaluation setup, and component comparison should be rendered clearly.
- Data visualization: high priority; use simple bars, lines, scatter plots, confusion-style matrices, or small-multiple panels with large labels and minimal ornament.
- Iconography: sparse and utilitarian; use only to support structure, not to decorate.
- Cropping and framing: square, grid-aligned, and document-like; avoid dramatic cinematic crops or poster-style depth.

## Slide Role Treatments
### Title slide
- Use a clear project title, presenter/date or project tag as a subtitle, and one restrained visual anchor such as a method sketch, a representative result, or a small dataset montage.

### Section divider
- Keep it simple: section title, one short line stating the goal of the section, and a subtle accent bar or light structured background.

### Explainer / architecture
- Make the system or method diagram the hero; place only the minimum text needed to orient the audience to inputs, modules, and outputs.

### Comparison / evidence
- Prefer one strong chart or a tightly aligned small-multiple grid; add concise takeaway labels such as "best", "fails here", "improves robustness", or "cost increases".

### Example / case study
- Show representative qualitative examples, input-output pairs, or failure-success comparisons with short captions that explain why the case matters.

### Conclusion / CTA
- End with three concrete takeaways, one unresolved issue or risk, and one next-step or ask for discussion.

## Consistency Invariants
### Always
- Keep backgrounds bright and readable.
- Make charts and axis labels large enough to read at presentation distance.
- Use explicit titles that state what the slide is about.
- Preserve consistent chart framing, legend placement, and card alignment across the deck.
- Separate method, evidence, and interpretation cleanly.
- Leave enough whitespace that each plot or diagram can breathe.

### Avoid
- Black cinematic backgrounds.
- Hero-photo-first compositions.
- Rainbow color overload.
- Dense full-page tables or spreadsheet screenshots.
- Tiny text blocks packed into corners.
- Decorative 3D effects, glowing UI frames, or launch-event styling.
- Overuse of logos, mascots, or unrelated visual metaphors.

## Prompt Pack
- `style_tokens`: academic lab meeting slide, bright neutral background, rigorous research presentation, diagram-led and chart-led layout, readable annotations, structured evidence panels, restrained technical design.
- `prompt_block`: Use a clean academic presentation style for a research group meeting. Favor bright neutral backgrounds, precise charts, readable labels, modular grids, and method or experiment diagrams. Make the slide feel rigorous, discussion-friendly, and technically credible rather than dramatic or commercial. Keep visual hierarchy strong, but allow enough detail for real experimental reporting.
- `negative_constraints`: no cinematic dark poster style, no brand-launch aesthetic, no giant hero photography, no dense unreadable tables, no decorative clutter, no rainbow palette, no tiny labels, no flashy infographic gimmicks.
