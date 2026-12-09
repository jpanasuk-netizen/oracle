# Property-Render Autopilot Funnel — 8-Domain Network
Source: Chris (@everestchris6) X article 2099161317999513600, adapted to our calculator network.

## The method (his)
1. Get the property (address + street-view photo).
2. AI render the property WITH the fix already done (render = the hook).
3. Build ONE page per property: render at top, the address, a form asking when they'd like a quote.
4. One plain line of outreach per channel:
   - postcard → full-bleed render on the front
   - email → the render as the image
   - SMS → the link to the page
   - Line: "This is your property with [the fix] done — here's where to see what it takes."
5. They land on the page, see THEIR house with the result, book a quote.

## Why it fits us
- Our calculators (generator-sizer, solar-sizer, hvac-load-calc, etc.) already produce the sizing
  numbers that justify the fix. The render makes it visual; the calculator result makes it credible.
- Lead form fields already staged on gs-repo (name / ZIP / phone + hidden sized_kw context).
- HARD GATE (unchanged): the form posts NOWHERE and no outreach is sent until Jeremy approves an
  operator deal in writing. Front-end only until then.

## Per-vertical render prompts (kie.ai / HeliosGen, one image per property)
| Vertical | Render prompt core |
|---|---|
| generator-sizer | standby generator installed on concrete pad beside the house, clean conduit, landscaping intact |
| solar-sizer | rooftop solar array fitted to THIS roof's planes and pitch, no glare, realistic panel layout |
| hvac-load-calc | new heat pump / condenser unit set on level pad at the side of the house |
| sump/whole-house (gs guides) | interior shot variant: finished, dry basement with unit installed |

Reference image = the property's street-view/frame photo. Same reference-image → render chain runs in
HeliosGen as a 2-node workflow.

## Page template
`property-render-page.html` in this folder — per-property checklist:
- [ ] Render full-bleed at top, address in the H1
- [ ] One line under it, plain words: what was sized, what it takes
- [ ] Calculator result embedded (sized_kw etc.) for credibility
- [ ] Quote form: name / ZIP / phone / "when would you like a quote" (date pick)
- [ ] Noindex until the operator deal is signed (page is per-property, never for organic SEO)

## Outreach sequence (draft-only, needs Jeremy's yes to send anything)
- Day 0: postcard (render front) OR email (render inline) with the one line + short link
- Day 4: SMS with the page link only
- Day 9: one plain follow-up, then stop
- Speed-to-lead and TCPA terms live in the operator deal (see gs-repo/lead-form-fields.md)

## Metrics that matter
1. Render→page open rate (short-link clicks)
2. Page→form start rate (the render either works or it doesn't)
3. Form→operator-accepted lead rate (validation rules in the deal)
