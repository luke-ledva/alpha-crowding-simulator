# Independent audit and change log

## Pre-lock

- Design reviews inspected matching constraints, hypotheses, resources and interpretive boundaries. Candidate set clarified; h5 response and total cost are not isolated speed/per-trade measures, H4 includes buying power; benchmark not risk-matched.
- Static code review found no blocking flaw in auction, settlement, timing, RNG or hypothesis estimands. Two corrections before locked run: zero-volume path retention (scenario-wide activity gate instead), half-response strict positivity and sign reversal through crossing. A1 registered at a3f4876. Original runner f8d2c12 and 1,500-path validation retained locally; corrected 1,500-path validation passed, both metadata/logs preserved publicly. No outcomes used to change the specification.
- Known scope decisions: 60 agents / 350 auctions rather than proposed 100/1,000; 200 locked seeds per cell; synthetic-only. No A12/E3 input data or external pricing sources.

## Locked / post-lock

Frozen commit a3f48762febe8bcf68eaace5e68f952ff933d8b9; exact file hashes verified against Git blobs. First locked run completed 6,000 paths across 30 cells in 26.64 seconds (native peak RSS 374,751,232 bytes macOS). No locked rerun or specification change.

Independent post-lock reviewer separately verified complete seed coverage, valid-count and all summary means, focal accounting identities, paired bootstrap / MCSE / t tests / Holm, Wilson event intervals, response estimates, half crossings, all selected trajectory boundaries and capacity crossing rule. No computational discrepancy.

Independent scalar demo trace reconstruction verified matching optimization, exact price/ID allocation, reservation, one-auction margin latch, forced-only quotes, cash/shares/debt/repayment/writeoff and lender balances for all 350 auctions. 6,546 filled order sides; 30 new triggers; 932 matched forced shares; $600,000 repaid; no default in this particular demo. Direct default unit fixture exercises writeoffs.

The following are material interpretation limits, not undisclosed fixes:

1. **Focal ID priority.** Identical forecasts can produce tied limits. The focal ID 0 receives first priority among ties under frozen rules. The independent reviewer observed 326 tied-quote auctions in the development stress fixture, including 220 in which focal fills occurred while some tied eligible peer remained underfilled. This illustrates a plausible structural advantage, not proof it explains H1. General crowding conclusions and real-world profitability claims are not supported. A new frozen ranking sensitivity on fresh seeds would be needed.
2. **Redundant H5.** Adoption 0 and adoption 1/rho 0 have identical signal assignments by construction; H5 exactly mirrors H1. Intermediate rho cases are distinct. This is not independent corroboration. Holm adjustment retains registered family.
3. **Stress tails.** Severe price distortions and warmup rebasing produce very large benchmark and excess magnitudes; all paths retained. No claim of actual systemic crisis probabilities.
4. **Provenance portability.** Original runner wrote one absolute path in hash manifest; checker resolves it against local scripts folder, preserving original metadata and hashes. No outcome file altered.
5. **Reporting definitions.** Gross is fee add-back, depth indicative total submitted size, defaults cumulative, recovery conditional on recovery. No fully no-trade or no-focal-fill locked paths; other undefined metrics retained. The public ledger is a development fixture, not every locked order. Runtime and memory machine-specific.

No code-level blocking issue remains in the stated synthetic outputs. Remaining conceptual issues limit research scope and are not resolved by a regression test. Future prioritization and calibration experiments are out of scope for the frozen run. Agents did not modify files during independent audit.
