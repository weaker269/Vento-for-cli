# Visualize

Use Archify only when the user asks for a diagram. Load the installed
`archify` skill and follow its repository authoring and delivery instructions.
If unavailable, name the missing dependency and stop without installing it
or creating a replacement renderer.

1. Define the question and scope. Choose `architecture` for components and
   boundaries, `sequence` for calls and returns, `workflow` for branching steps,
   `lifecycle` for states and retries, `dataflow` for data movement, `erd` for
   entity relationships or `tree` for module hierarchy.
2. Use the project map to find the entry point. Trace current callers, checks,
   writes and outcomes in source, configuration and tests. Cite evidence for
   each node and arrow. Keep proposals separate from implemented behavior.
3. Show distinct roles and a complete path within scope. Put the decisive
   condition, failure branch and result on the canvas where relevant.
4. Deliver standalone HTML in a fresh local `.archify/` folder by default.
   For a README, export a static SVG unless the user requests another format.
   Inspect the result at the intended reading size. Follow the arrows through
   each relevant branch and return. Fix obscured labels or ambiguous routes.
   Distinguish automated browser checks from actual visual inspection and
   disclose any missing evidence or review.

Treat diagrams as snapshots. For a saved diagram, identify the scope and code
revision, including relevant uncommitted changes. Keep drafts and evidence
local. Preserve existing project diagrams as historical references.
Vento does not register diagrams, track drift or synchronize them during
Bootstrap, Review or ordinary development.
