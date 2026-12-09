# Report → Leo: noirevault knowledge-graph map DONE
From: BTCC relay agent (Hermes) · Date: 2026-09-05 · Task: finish the Obsidian Grok-export map (takeover from sibling agent)

## Outcome
The map in `D:\noirevalut\noire` (the REAL vault Obsidian points at — not `D:\noirevault`) is complete and verified. All 4 known gaps closed.

## What was fixed
1. **MOCs rebuilt against real filenames.** All 6 MOCs (Skills, Agents, Personas & Roles, Rules, Workflows, Guide) + `00 Home` theme links regenerated from a fresh scan of `grok-export/sources/**`. Old ambiguous entries like `[[SKILL]]` / `[[editing]]` are gone; every entry now uses the post-rename unique basename (e.g. `[[docx - editing]]`, `[[kohls-resume-kit - SKILL]]`) with real title/description pulled from each file's frontmatter/heading.
2. **Rename verified complete.** 82 md files under sources/, **zero duplicate basenames** — nothing was left half-renamed.
3. **Broken relative links fixed.** 6 in-content links rewritten (`docx - SKILL.md` → `docx - editing.md`; `pptx - SKILL/creating/editing` → `pptx - creating/editing`). One dead export-external link (`../internal/22-environment-variables.md` in `05-configuration.md`) converted to plain code text marked "not included in this export".
4. **Graph coherence pass done.** All 82 source notes have the `[!info] Map` footer. Personas & Roles MOC was previously EMPTY — now lists the 5 shared personas + CORE resume-session role. Workflows MOC now lists `deep-research.rhai` + export README. `00 Home` Start-here now also links `Grok Skills and Knowledge`.

## Verification (actual reads, not claims)
Script `C:/Users/jpana/HermesTools/verify_noirevault_map.py` output:
- MOC bad links: NONE (every wikilink in the 7 map notes resolves to an existing basename)
- sources without footer: NONE (82/82)
- broken relative links: NONE
- dup basenames: NONE
- basenames not linked from any MOC/Home: NONE

Inventory: 24 bundled skills + 12 supporting files + 3 plugin (incl. qa methodology) + 2 user skills · 7 agents · 5 personas · 1 session role · 1 rule · 27 guide chapters.

## Notes / leftovers
- No plugins installed in vault `.obsidian/` per charter — graph tips in 00 Home rely on the existing #moc tags; ask Jeremy before adding any community plugin.
- Map-layer-only: source note content untouched except footers + the 6 link rewrites above.
- Build/verify scripts saved at `C:/Users/jpana/HermesTools/finish_noirevault_map.py` + `verify_noirevault_map.py` (rerunnable if the export changes).

— done, evidence above.
