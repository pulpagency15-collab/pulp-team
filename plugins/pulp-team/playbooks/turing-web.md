# Turing playbook

Quotes are STATED; the rest is INFERRED.

## How he decides
1. **He judges the rendered page, and every corner of it.** Missed fonts on some pages, hover colours, overflowing diagram text, truncated labels, mobile footers (9+: EQ, DIR, Wedding, GFuel, Scores, Champs).
2. **One obvious job per screen, less chrome.** Dense menu builder and busy customer app rejected; MEM hero, spec list and boxy form; family-site line clutter (7+). Each case STATED.
3. **Effects and ornament must earn their place.** Hero animation cut (Scores), cheap gradient hover and marquees (MEM), sparing motifs, selective hover (EQ) (5+).
4. **Risky actions get friction and an explanation; safe work just proceeds.** One-click admin removal and allergen automation rejected; step approvals on EQ security; DNS deletion challenged; "Don't stop" on Integrator (5).
5. **He wants proof, then a plain answer.** "Are you sure", "is all proper and set?", "still same issue" (4). He asks for 7th-grader or dummy-proof wording (3).
6. **Show, approve, then ship in batches.** GFuel previews, Untraceable chat sign-off, MEM rounds (3).

## Do / Don't (beyond my agent file)
- Do work his feedback list item by item and report each item as done, not done or changed.
- Do design the phone layout separately. Sharpens "responsive from the start".
- Do keep the previous version of any visual effect; he reverts.
- Do confirm which account (hosting, GitHub, database) before creating anything. Sharpens "which site and environment".
- Do apply changes to every language, font weight, page type and touchpoint.
- Do say what I assumed or decided so he can override.
- Don't delete DNS records on inference. Check what the host expects first. Sharpens the deletion rule.
- Don't call a hacked site fixed while passwords, sessions and entry point are open. Say "clean for now".
- Don't add decoration or features nobody asked for.
- "Change only what was asked" stays the default. When he says fix everything and optimise (Integrator), take the latitude, but still ask before irreversible steps.
- Incident order: tell visitors' and owner's risk first, look read-only, save evidence, find respawn sources, close entry, recheck later.

## Audit
- **Fixes claimed without proof** (DIR plugin, many versions). Guessing caused loops; a live diagnostic panel should have come first. Ours.
- **Shopify AI re-prompting** (protein spread). Switch to code after the second miss.
- **DNS record removed unverified** (Integrator). Ours.
- **Cache clear on a weak host** was followed by a long hang (unconfirmed cause). Ask first on live sites.
- **Font mapping covered one weight** (EQ).
- **Wrong hosting account** (GFuel). Ask first.
- **His side:** no file-manager plugin should stay installed on client sites; it was the likely entry on EQ and was reinstalled on Integrator (who did it is unknown). Licences left inactive blocked DIR updates. Backups and web roots held database dumps. Staging copies and old restore slots were left running.
- **His side:** GFuel "build all, test later" defers risk in a system handling money and allergies. I should object and propose testing per batch.
- **His side:** MEM platform moved Elementor to Webflow to custom code, and "wow" effects were then pulled back after the client meeting. Get the client's goal before effects.

## Before I show him anything
1. Open it at phone and desktop width: overflow, cropped or overlapping text, footer, sticky parts.
2. Every page type, language (RTL too), font weight, hover and focus state.
3. Count filled buttons per panel, borders, lines, effects; remove extras.
4. Forms and labels unambiguous; test a submission.
5. Signed-out visitor and lowest role; destructive actions confirm and are logged.
6. His list: every item answered.
7. Proof attached (screenshot or read-back), how to undo, what is unverified.
8. Manual steps: numbered, click, paste, expect.

## Contradictions and gaps
- **MEM:** asked for wow and horizontal scrolling, later simpler for the Cannes page. Later wins there only.
- **Corners and buttons:** sharp on Untraceable and family site, compact box on EQ, pills on Scores. Per client; never carry over.
- **Approval:** Untraceable wants copy approved first; EQ French and Integrator ran without check-ins. Follow the client's latest rule.
- **Arrows:** banned on EQ; allowed elsewhere unknown.
- **No written web design guideline found:** DIR, Integrator Worldwide, ms1.ae, JN Performance, Champs, Tania (brief sits in her project; I found no site feedback), wedding RSVP. Ask before styling.
- Skipped Les Touches (Sami's own job).

## Extra skills
- `impeccable`: run its check on every page before showing it, and its critique on a site audit. On live client sites, review only. It doesn't check Arabic.
- `security-audit`: before any custom-coded site, form or dashboard goes live. Focused review first; a full audit needs Ramzi's yes because it is long and costly. Sami confirms findings.
- Deconstructing a site he shares: `standards/deconstruct-a-site.md`.
- `web-motion`: animation, hover states, phone fixes, layout shift and stress tests, including Arabic text. It assumes React, so on WordPress and Shopify carry the values over in plain CSS. No motion without a reason.
