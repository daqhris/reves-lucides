# Check against the December 2026 charter and REINE

Sources: `Charte-SASP_Dec2026.pdf` (values only) and `REINE-SASP-Dec2026.pdf` (rules of procedure, merged with the former charter content).
The script's scene, roles and event cards were written for the earlier charter. What changed in the stage page (`tools/reine_patch.json`, applied by `tools/build_stage.py`):

| Item | Before | Now |
|---|---|---|
| "Ce que dit la charte" boxes | cited the charter | cite the rules (règlement); the charter now holds values only |
| Annual cap | "amount not fixed" | 250 € per person per year (scene 1, card 7) |
| Scene 1 gap list | cap amount, who transfers | proof-of-payment formats; who transfers (permanences committee records, finance committee follows accounts) |
| Card 2 (fund below reserve) | reserve rule only | reserve ≥ 250 €/person/year and supporters' 15 €/month |
| Card 3 (late dues, urgent drugs) | management committee with two options | committees decide nothing without an express AG mandate; AG discusses exceptional requests; exceptional AG possible |
| Card 4 (conflict) | "comité de résolution des conflits" | "comité de la bonne entente": mediation, recommendations, no sanctions (AG alone) |
| Card 5 (large donation) | donations feed a reserve fund | donations are part of the funding, pooled, never returned |
| Card 6 (journalist) | charter silent | rule on use of the name, logo and image of SASP |
| Card 8 (no bank account) | "no cash box" | cash is allowed when transfers are impossible, but more cumbersome |
| Tab "Charte & fichier" | charter | "Règlement & fichier" |
| Claire's donation | "fonds de réserve" | common fund |

## Not changed, to review
- Ledger starting figures (14 members, 4,200 €, 3 late payers) are invented for the simulation.
- Mohamed's card (child of 8): under the rules a person with dependents pays 5 € for themselves and those in their care; not yet written on the card.
- New rules without a card: 3-month waiting period for regularisation costs and the 30 % contribution; vitamin D; 15 € per child per holiday camp; the four committees (management, finance, permanences, good understanding) and 6-month mandates.
- Arabic strings were written by Claude and need a native proofreader.
- The REINE reserves the use of SASP's name, logo and image "for personal purposes" to prior agreement of the members or an Assembly vote, and says sums earned through the name for economic purposes go to the common fund. Whether this applies to the performance is for the collective and the artist to settle; nothing here decides it.
