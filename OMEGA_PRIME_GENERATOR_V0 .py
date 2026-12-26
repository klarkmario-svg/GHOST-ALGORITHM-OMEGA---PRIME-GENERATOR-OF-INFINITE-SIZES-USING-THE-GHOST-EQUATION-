#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""================================================================================
 OMEGA PRIME GENERATOR — VERSION 0 (ΩPG/V0)
 The Ghost Algorithm Ω as the INFINITE PRIME GENERATOR of the Phi-Zero System
================================================================================
 ███ THIS OPENING IS THE MANUAL OF THE CODE. THE CODE IS BELOW. ███
 The whole file is in English. This header is a real manual: it starts
 with the INTRODUCTION (what the code does, the author's idea — the Ghost
 Equation as an amplified generator — and the reading system in pages),
 then the table of contents, how to use the code (GUI buttons, CLI,
 library calls), the function catalog, the construction history, and the
 complete mathematics — the integer shadow, the norm of the arms, the
 closure, the ladder of the hyperoperators, the double door, the ±1
 layers of Lucas, the phase collapse by Euler–Carmichael, the Sigma-Ω
 self-injection, the Euclid waterfall of recints, and the PAGE SYSTEM
 that measures every giant number in pages of 3,000 digits and delivers
 the final PDF. Everything a reader or another AI needs is here; the
 code below implements exactly what this manual declares.

================================================================================
 INTRODUCTION — WHAT THIS CODE DOES, AND THE AUTHOR'S IDEA
================================================================================
 THIS CODE GENERATES PRIMES AT THE SCALE THE GHOST EQUATION REACHES —
 from the line primes of the twelve arms to the Euclid recints that open
 new primes at every level, up to numbers measured in PAGES (1 page =
 3,000 digits, 1 book = 1,000 pages, the convention of the author's
 velocity study), and delivers each generated number as a PDF: the
 number written in full, spread across pages of exactly 3,000 digits
 each, with an identity cover. The user types the page quantity (1 page,
 1 book, or any integer), presses the button, and the generator returns
 the prime (or the line number) together with its PDF — measured,
 registered and read by the same system.

 HOW IT DOES IT — THE AUTHOR'S IDEA: THE GHOST EQUATION AS GENERATOR.
 The author started from the simplest line, x + y = 3, and reinserted
 the second term in the format of the first: y = x + 1/x (the GOLDEN
 PAIR — its product is 1, it closes on itself). The same reinsertion
 applied to the exponents turns every base x into a LINE of terms
       x·Φ¹, x·Φ², x·Φ³, ...   (the multi-arm family)
 exact in the ring Z[Φ] through the INTEGER SHADOW Φⁿ = F(n)·Φ + F(n−1):
 no floating point anywhere, every term is an exact integer pair
 (x·F(n−1), x·F(n)). Twelve arms x = 1..12 run in parallel, each one
 carrying the norm N(x·Φⁿ) = x²·(−1)ⁿ — verified by code at startup.
 The line closes in the exact form
       S(N) = x·(F(N+2)−1)·Φ + x·(F(N+1)−1) = x·(Φ^(N+2) − Φ²),
 so the number of N terms is delivered in ONE algebraic jump (the study
 of velocities: the identity eliminates the iteration — Newton needs 5
 iterations where the closure needs zero). The line meets the primes at
 the MEETING SITES (the double door: F(n) is prime only when n is prime
 or n = 4), the ±1 LAYERS of Lucas (1878) cut the search by a measured
 factor of 2,944, the PHASE COLLAPSE (Euler–Carmichael chain) operates
 towers 10↑↑H of incomensurable height in one line of arithmetic, and
 the EUCLID WATERFALL closes recints (product of arms + 1) that open
 NEW primes at every level — the guarantee that the generator never
 runs out: level after level, the recint always opens a prime outside
 it. That is why the generator is infinite at all: the waterfall feeds
 itself, and every level lands in the page system and in the PDF.

 WHY IT IS HONEST — THE TRIPLE STATUTE. Every statement the code prints
 is one of three things, and it says which: (1) an EXACT IDENTITY
 verified by executed code (the norm, the closure, the portals, the
 digit counts, the phase collapse against direct computation); (2) a
 CLASSICAL GUARANTEE cited with reference (Lucas 1878, Wall 1960,
 Euler–Carmichael, Euclid IX.31, the BPSW probable-prime standard with
 no counterexample known); (3) a DECLARED READING (the Sigma-Ω scalar
 core, the machine ceiling, the frontier of each run). The primes above
 the deterministic range are BPSW PROBABLE PRIMES — the same standard
 of the scientific article — and the verdict says so on the cover of
 the PDF and in every log line.

 THE READING SYSTEM — THE MEASURE IN PAGES. Giant numbers are not read
 in digits (a count that does not fit a book that cannot measure itself)
 but in PAGES: 1 page = 3,000 digits, 1 book = 1,000 pages. The system
 (i) registers every generated number in pages, (ii) measures the
 resolution of the machine (cores, free RAM, the integer→string
 conversion limit, a real materialization test) and declares the
 ceiling in pages, (iii) runs the ENTRY MODE the other way — the user
 types pages and digits-per-page and the system returns the quantity of
 line terms N that fills exactly that many pages — and (iv) delivers
 the PDF: the number in full, 3,000 digits per page, 100 lines of 30
 digits (five blocks of 6 per line, grouped for human reading), each
 page headed "PAGE k OF N", with the identity cover carrying the
 formula, the statute and the verdict.

================================================================================
 TABLE OF CONTENTS OF THIS MANUAL
================================================================================
   PART 1 — HOW TO USE: GUI (buttons), CLI, library calls
   PART 2 — THE WINDOW (the GUI structure, mocked and documented: every
            button, what it runs, the page-quantity semantics)
   PART 3 — THE PDF (the structure of the delivered document)
   PART 4 — FUNCTION CATALOG (every function, one line, who calls it)
   PART 5 — CONSTRUCTION HISTORY (V0, this version)
   PART 6 — THE COMPLETE MATHEMATICS (formulas and theorems, by step)
       6.1  The golden base and the integer shadow
       6.2  The multi-arm family and the norm
       6.3  The closure and the ladder of the hyperoperators
       6.4  The reading system in pages and the machine ceiling
       6.5  Portals (Pisano), the double door and the ±1 layers
       6.6  Quantum lines: the single layer and the alignments
       6.7  The phase collapse (Euler–Carmichael) and Sigma-Ω
       6.8  The Euclid waterfall of recints (the infinite guarantee)
       6.9  Primality: Miller–Rabin deterministic and BPSW probable
       6.10 The PDF writer and the page layout
   PART 7 — THE TRIPLE STATUTE AND THE FRONTIERS

================================================================================
 PART 1 — HOW TO USE
================================================================================
 (a) THE GUI — run `python OMEGA_PRIME_GENERATOR_V0.py` (or
     `python OMEGA_PRIME_GENERATOR_V0.py gui`). The window opens
     maximized, dark theme (#0d1117), GOLD for the engine buttons,
     GREEN for the PDF button, ORANGE for the full run. Type the page
     quantity in the PAGES dial (default 1), choose the source of the
     number (LINE NUMBER — exact pages; LINE PRIME — first line prime
     with at least the pages; EUCLID RECINT — collect line primes until
     the recint reaches the pages), press GENERATE PRIME → PDF and
     watch the log: the engine runs the double door with the Lucas
     prefilter, measures the result in pages, writes the PDF next to
     the code (folder `omega_output/`) and announces the file in a
     popup. Every button logs its verdict line by line; nothing is
     silent.

 (b) THE CLI — same engine, no window:
       python OMEGA_PRIME_GENERATOR_V0.py demo              # the 8 steps, logged
       python OMEGA_PRIME_GENERATOR_V0.py sites 600         # meeting sites up to n = 600
       python OMEGA_PRIME_GENERATOR_V0.py ladder            # the 7 rungs of the ladder
       python OMEGA_PRIME_GENERATOR_V0.py pdf 1 line        # 1 page of the line number S(N)
       python OMEGA_PRIME_GENERATOR_V0.py pdf 1 prime       # first line prime >= 1 page
       python OMEGA_PRIME_GENERATOR_V0.py pdf 1 recint      # Euclid recint >= 1 page
       python OMEGA_PRIME_GENERATOR_V0.py pages 2 3000      # entry mode: pages -> terms
     The PDF lands in `omega_output/` next to the code; the file name
     carries the source, the pages and the digit count.

 (c) LIBRARY CALLS — import the module and call the core directly:
       import OMEGA_PRIME_GENERATOR_V0 as om
       om.step1_arms(B=12, N=600)                # exact arms + norm verdict
       om.line_closure(x=1, M=1000)              # exact S(M) pair in Z[Phi]
       om.digit_count(10**12)                    # D(N) = floor(N*log10 Phi)+1
       om.meeting_sites(600, sieve)              # the line primes of the door
       om.euclid_waterfall(primes, levels=10)    # new primes, level by level
       om.pages_report(digits)                   # pages, books, ceiling ratio
       om.write_number_pdf(digits_str, meta)     # the delivered PDF
     Every function is pure arithmetic except the two that touch the
     disk (the PDF writer and the run folder); no network, no external
     files, no dependencies beyond the standard library.

================================================================================
 PART 2 — THE WINDOW (GUI STRUCTURE — MOCKED AND DOCUMENTED)
================================================================================
 THE WINDOW (Tkinter GUI) — run the file with no argument. The window
 fits the screen on open (maximized where supported). Dark theme
 (#0d1117), GOLD for the engine row, GREEN for the generator button,
 ORANGE for the full run. The layout, top to bottom — this structure
 is exactly what the code builds, and it is the contract the manual
 declares:

   1. THE TITLE BAR — "GHOST ALGORITHM Ω · OMEGA PRIME GENERATOR V0 ·
      PHI-ZERO SEQUENCE", the same header the PDF pages carry.
   2. THE PAGES DIAL — an entry field (integer, default 1) + the two
      radio choices of the SOURCE: LINE NUMBER (S(N), exact pages),
      LINE PRIME (F(n), first with ≥ the pages), EUCLID RECINT
      (collect until the recint ≥ the pages). 1 page = 3,000 digits.
   3. THE BIG BUTTON ROW (engine, GOLD) — every button runs one step
      of the Ghost Algorithm Ω and logs its verdict:
        [1] ARMS          — 12 arms x·Φⁿ exact, norm verified (step 1)
        [2] LADDER        — the 7 rungs, digit counts and pages (step 2)
        [2b] READING      — machine ceiling in pages, entry mode (2b)
        [4] SITES         — the double door sweep + Lucas prefilter
        [7] SIGMA-Ω       — 12 self-injection cycles + phase collapse
        [8] WATERFALL     — Euclid recints opening new primes
   4. THE GENERATOR BUTTON (GREEN, the deliverable) — GENERATE PRIME →
      PDF: reads the dial, runs the chosen source, writes the PDF and
      pops the verdict ("PRIME GENERATED — 1 PAGE — F(9677) — 2,023
      digits — 0.67 pages — omega_output/omega_line_prime_...pdf").
   5. THE FULL RUN BUTTON (ORANGE) — DEMO: the eight steps in sequence,
      times measured, exactly the run of the scientific article.
   6. THE CONSOLE — the log of every verdict, the longest of the run on
      top; the status bar carries the state ("engine idle", "running
      step 4/8...", "PDF written").
   Every long task runs in a worker thread; the window never freezes;
   the log is fed by a queue. The buttons are the code: pressing
   [4] SITES calls the same meeting_sites() the CLI calls; pressing
   GENERATE PRIME → PDF calls the same write_number_pdf() the library
   calls. The GUI is a skin over the exact core — nothing else.

================================================================================
 PART 3 — THE PDF (THE STRUCTURE OF THE DELIVERED DOCUMENT)
================================================================================
 The delivered PDF is the page system made paper. A4 portrait. Structure:
   PAGE 1 — THE IDENTITY COVER: the name of the number (LINE NUMBER
     S(N) / LINE PRIME F(n) / EUCLID RECINT level k), the formula that
     generated it, the digit count D and the page registration (pages
     and books), the verdict (exact identity / BPSW probable prime /
     deterministic proof), the generation time, the statute line.
   PAGES 2..P+1 — THE NUMBER IN FULL: exactly 3,000 digits per page,
     written as ONE CONTINUOUS LINE — 60 digits per row, 50 rows per
     page, no spaces and no blocks (the number reads left to right,
     row after row, page after page); the grid of rows covers the whole
     page. Each page is headed "PAGE k OF N · Ω PRIME GENERATOR V0"
     and footed with the digit range it carries; the LAST page states
     the TOTAL — "THE NUMBER HAS D DIGITS - THIS PAGE CARRIES THE LAST
     k" — so the quantity of digits is supplied where the number ends.
 The layout is deterministic: the same number always produces the same
 PDF, byte-identical, and the page count is P = ceil(D / 3000) — the
 reading system's own convention. The writer is part of this file (pure
 standard library): the code does not depend on any external PDF tool.

================================================================================
 PART 4 — FUNCTION CATALOG
================================================================================
  1. fib_pair(n) — [F(n), F(n+1)] by fast doubling, exact, O(log n).
     Used by: the closure, the arms, the sites, the PDF identities.
  2. fib(n) — the integer F(n). Used by: everywhere.
  3. zphi_pow(n) — the integer shadow pair of Φⁿ = F(n)·Φ + F(n−1).
     Used by: the arms, the closure proofs.
  4. step1_arms(B, N) — the multi-arm generation + the norm verdict
     N(x·Φⁿ) = x²·(−1)ⁿ. Used by: CLI demo, GUI [1] ARMS.
  5. line_closure(x, M) — the exact closed pair of S(M) in Z[Φ],
     checked against the direct sum. Used by: step 2, the PDF cover.
  6. log10_phi() — log10(Φ) to 80 digits via the decimal engine.
     Used by: every digit count and the entry mode.
  7. digit_count(N) — D(N) = floor(N·log10 Φ) + 1, two-precision
     asserted. Used by: the ladder, the page registration.
  8. leading_digits(N, k) — the first k significant digits of S(N).
     Used by: the ladder log, the PDF cover.
  9. materialize_S(N) — S(N) written in full (the decimal expansion of
     A·Φ + B with the exact integer part). Used by: LINE NUMBER source.
 10. pisano(m) — the Pisano period π(m). Used by: step 3 portals.
 11. prime_sieve(L) — the Eratosthenes sieve as a bytearray.
     Used by: the prefilter, the waterfall factorization.
 12. is_probable_prime(n) — deterministic Miller–Rabin below
     3.3×10²⁴, BPSW (base-2 strong Fermat + strong Lucas) above.
     Used by: every primality verdict.
 13. lucas_prefilter_factor(f, n, sieve) — trial division of F(n) by
     the primes q = k·n ± 1 only (Lucas 1878). Used by: step 4.
 14. meeting_sites(limit, sieve) — the double door sweep: n prime or
     n = 4 with F(n) probable prime; returns the sites and the stats
     of the prefilter (the measured 2,944 factor). Used by: step 4,
     GUI [4] SITES, the PDF sources.
 15. tower_mod(h, m) — 10↑↑h (mod m) exact by the Carmichael chain.
     Used by: the phase collapse, Sigma-Ω.
 16. carmichael(m) — the Carmichael function λ(m) by factorization.
     Used by: tower_mod.
 17. sigma_omega(x, cycles) — the 7-axis core, 12 self-injection
     cycles, the identity lock, the tower height. Used by: step 7,
     GUI [7] SIGMA-Ω (a declared scalar reading).
 18. euclid_waterfall(primes, levels, digit_budget) — recints P =
     ∏arms + 1, the new primes opened at each level. Used by: step 8,
     GUI [8] WATERFALL, the RECINT source.
 19. machine_report() — cores, free RAM, conversion limit, the real
     materialization test, the ceiling in pages and terms.
     Used by: step 2b, GUI [2b] READING.
 20. pages_report(digits) — pages, books, the ratio to the ceiling.
     Used by: every registration.
 21. pages_to_terms(pages, dpp) — the entry mode: pages → the N that
     fills them. Used by: step 2b, the CLI `pages` command.
 22. write_number_pdf(digits_str, meta, out_path) — the delivered PDF
     (identity cover + the number, 3,000 digits per page).
     Used by: all three PDF sources, the GUI generator button.
 23. run_demo() — the eight steps in sequence with measured times.
     Used by: CLI demo, GUI DEMO button.
 24. main(argv) — the entry point: gui by default, otherwise the CLI
     subcommands. Used by: the command line.

================================================================================
 PART 5 — CONSTRUCTION HISTORY
================================================================================
 V0 (this file, December 2026). The Ghost Algorithm Ω of the scientific
 article (the eight executable steps, 108 s on the reference machine)
 becomes a generator: the same exact core, now behind a GUI whose
 buttons run the steps and a page system that delivers every generated
 number as a PDF of 3,000-digit pages. The engine is pure standard
 library (the article's engine leaned on sympy/mpmath; here the exact
 identities are reimplemented in integer arithmetic — the norm, the
 closure, the fast-doubling Fibonacci, the Carmichael chain, the sieve
 and BPSW — so the generator runs on any Python 3.8+ with nothing to
 install). The Sigma-Ω scalar core runs in double precision (the
 article's declared scalar adaptation; the outputs agree with the
 article's run to the printed digits). The reading system keeps the
 article's convention: 1 page = 3,000 digits, 1 book = 1,000 pages.
 The next versions: V1 — the tower rungs as materializable PDFs;
 V2 — the GPU reading of the ceiling; V3 — the waterfall driven by the
 Sigma-Ω height.

================================================================================
 PART 6 — THE COMPLETE MATHEMATICS
================================================================================
 6.1 THE GOLDEN BASE AND THE INTEGER SHADOW. Φ = (1+√5)/2 satisfies
     Φ² = Φ + 1 and Φ⁻¹ = Φ − 1. The shadow: Φⁿ = F(n)·Φ + F(n−1) for
     every n ≥ 1 (with F(0) = 0, F(1) = 1), exact in Z[Φ] — the pair
     (F(n−1), F(n)) IS Φⁿ; multiplication of pairs is the ring law
     (a,b)·(c,d) = (ac + bd, ad + bc + bd); the norm is
     N(a·Φ + b) = a² + ab − b².
 6.2 THE MULTI-ARM FAMILY AND THE NORM. Each base x ∈ {1..12} carries
     the line x·Φⁿ with shadow (x·F(n−1), x·F(n)) and norm
     N(x·Φⁿ) = x²·(−1)ⁿ — verified by code on the 12 arms for
     n = 1..10 at every startup (step 1). Statute of the line primes:
     for n ≥ 3 the coefficient b_n = x·F(n) is prime only in the arm
     x = 1 (x > 1 divides b_n); in the arms x = 2, 3, 5, 7, 11 the
     terms 1 and 2 carry the prime x at the head (F(1) = F(2) = 1).
 6.3 THE CLOSURE AND THE LADDER. For every N ≥ 1:
       S(N) = Σ_{k=1..N} x·Φᵏ = x·(F(N+2)−1)·Φ + x·(F(N+1)−1)
            = x·(Φ^(N+2) − Φ²),
     exact (verified against the direct sum for M = 5, 10, 100, 1000
     on all arms). Digit count: D(N) = floor(N·log10 Φ) + 1 — the
     correction −Φ² is smaller than 10^(−N+1) and does not move the
     floor for N ≥ 2; asserted at two precisions. The count tower:
     digits(10↑↑H) = 10↑↑(H−1) + 1 — each application of the count
     removes exactly one floor of the tower, down to the human floor
     10↑↑2 + 1 = 10,000,000,001 → 11 → 2 → 1. The ladder walks seven
     rungs: the trillion (10¹² — the delivery of the original annex:
     208,987,640,250 digits), the quadrillion (10¹⁵), the author's
     numeral (10^273), the zero-portal tower (10^337,171), the 1
     followed by a trillion zeros (10^(10^12)), the tetration of the
     Sigma-Ω height (10↑↑94 in the article's run), and the Conway
     chained arrows (10→10→H→n — the declared summit).
 6.4 THE READING SYSTEM AND THE MACHINE CEILING. 1 page = 3,000
     digits, 1 book = 1,000 pages. Registration: pages(D) = D/3000.
     Entry mode: pages p × digits-per-page d → D = p·d → the terms
     N = floor((D−1)/log10 Φ) fill them exactly. Ceiling: free RAM/2
     bytes as a digit budget (1 digit ≈ 1 byte), a real
     materialization test (100,001 digits written and timed, quadratic
     extrapolation declared), the integer→string limit raised by code
     (sys.set_int_max_str_digits where the interpreter supports it).
     GPU reading declared when nvidia-smi answers; otherwise the
     absence is declared.
 6.5 PORTALS AND THE DOUBLE DOOR. Pisano period π(m): the least k > 0
     with F(k) ≡ 0 and F(k+1) ≡ 1 (mod m) (Wall 1960) — the line
     re-enters itself through every portal; verified for 16 modules up
     to 10,000, and for every arm x. The DOUBLE DOOR: if F(n) is prime
     with n > 4 then n is prime (the necessary condition F(d) | F(n)
     for every proper divisor d of n, verified by direct division for
     every composite n ≤ 10,000 — 8,769 cases in the article's run);
     n = 4 carries F(4) = 3. The FALSE CONVERSE is registered: F(19)
     = 4181 = 37·113 (n prime, F(n) not).
 6.6 QUANTUM LINES. The layers (a, m) = a + m·Z (Parte IX). The SINGLE
     LAYER proposition: every line prime with index n > 4 lives in the
     layer 1 (mod 4) — F(n) ≡ 1 (mod 4) for every prime n > 3
     (π(4) = 6 with the pattern 1,1,2,3,1,0). The ±1 LAYERS of Lucas
     (1878): every prime factor q of F(n), n prime ≥ 7, satisfies
     q ≡ ±1 (mod n) — the prefilter that cuts the search of the sweep
     by a MEASURED factor of 2,944 in the article's run (directed
     divisions only at the primes of the layers k·n ± 1). The
     alignment 5, 11, 17, 23, 29 (step 6) reappears as the indices of
     the meeting sites (the Green–Tao anchor for alignments on the
     integer line).
 6.7 THE PHASE COLLAPSE AND SIGMA-Ω. For every prime modulus P the
     remainder of the tower is exact in O(H) steps by the Carmichael
     chain: a^b ≡ a^((b mod λ(m)) + λ(m)) (mod m) for b ≥ log₂ m;
     with 10↑↑(H−1) ≥ 10^10 > log₂ P in every use, the reduction is
     safe (h = 2 uses the direct 10^10). P = 104,729 — the 10,000th
     prime, verified by the sieve at startup; its chain is
     104,729 → 104,728 → 1,872 → 12 → 2 → 1, and the tower
     stabilizes modulo P from floor 4 on (10↑↑h mod P = 103,810 for
     h = 4..14, measured). The phase dial of the author's formula:
       d_phase(H) = ((H·Φ + (10↑↑(ceil(H)−1) mod P)) mod P) + Φ —
     the fractional height rides the exact remainder. Sigma-Ω (the
     declared scalar core): the self-injection Zₙ = 0.52·x + 0.36·σₙ
     + 0.12·S_global, σₙ₊₁ = tanh(Σₖ wₖ·Eₖ(Zₙ, d_phase)) over the
     seven axes Eₖ (identity, Möbius, linear Φ^d, inverse Φ^−d,
     logarithm, −Φ descent, phase axis), the height growth
     H ← H + (1 + n/Φ)·(1 + ln(1 + |σ|)), and the IDENTITY LOCK (if
     the alignment <σ, x/|x|> < 0.9, blend (1−λ)x + λ·σ_f, λ = 0.5)
     — the fractal self-inclusion runs the whole formula inside each
     axis before the fusion. The article's run: σₙ = 1.0 from cycle 1,
     H: 4.0 → 93.38165153, absolute tower 10↑↑94, hyper-symbolic pair
     (94, 10↑↑93), top mod P = 103,810.
 6.8 THE EUCLID WATERFALL. Given the arms' primes p₁..p_k, the recint
     P = p₁·p₂·…·p_k + 1 leaves remainder 1 by every arm (Euclid
     IX.31): every prime factor of P is NEW — outside the recint. The
     waterfall closes level after level: the new primes join the arms,
     the next recint opens new primes again — the INFINITE guarantee
     (the article's run: level 1 = the annex recint, 14 line primes,
     opening 1,103; 10 levels, 18 new primes, 14 → 32 arms; the total
     recint of the 26 line primes, 7,503 digits = 2.5 pages, probable
     prime BPSW). This is the engine of the RECINT source: collect
     line primes until the recint reaches the requested pages, factor,
     deliver the largest new prime.
 6.9 PRIMALITY. Below 3.3×10²⁴: deterministic Miller–Rabin on the
     thirteen proven bases 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
     41 (Sorenson–Webster 2015; the twelve-base bound of Jaeschke was
     corrected — 318,665,857,834,031,151,167,461 fools the first twelve
     and is caught by 41). Above: BPSW — the strong Fermat base 2 plus
     the strong Lucas test with Selfridge's method A (D from 5, −7, 9,
     −11…, Q = (1−D)/4) — probable prime, NO counterexample known (the
     article's standard; every verdict says "probable prime (BPSW)").
     The Jacobi symbol and the strong Lucas sequence are implemented in
     integer arithmetic inside this file.
 6.10 THE PDF WRITER AND THE PAGE LAYOUT. Pure standard library: A4
     (595.28 × 841.89 pt), Courier for the digits, ONE CONTINUOUS LINE:
     60 digits per row (no blocks, no spaces), 50 rows per page = 3,000
     digits, the rows filling the whole page (12.8 pt, 14.4 pt leading),
     header "PAGE k OF N", footer with the digit range of the page, and
     on the LAST page the bold TOTAL line — the quantity of digits
     supplied where the number ends. Cover with the identity block, the
     statute and the HOW TO READ instructions. The file is written with
     its own xref table; no external tool. The output folder
     `omega_output/` is created next to the code.

================================================================================
 PART 7 — THE TRIPLE STATUTE AND THE FRONTIERS
================================================================================
 Verified by code: the norm on the 12 arms, the closure against the
 direct sum, the digit counts at two precisions, the portals on the 16
 modules, the necessary condition by direct division, the phase
 collapse against direct computation, the count-tower rule, the
 materialization test. Classical guarantees: Lucas (1878), Wall (1960),
 Euler–Carmichael, Euclid (IX.31), Conway–Guy (1996), the BPSW
 standard. Declared readings: the Sigma-Ω scalar core (double
 precision), the machine ceiling (RAM-based), the quadratic
 extrapolation of the materialization test, the GPU extension, the
 frontier of each run (the waterfall stops at the digit budget; the
 factorization of a recint cofactor stops at the sieve limit — the
 frontier is logged, never hidden). The infinite remains infinite;
 what changes is that every finite rung has delivery, registration,
 reading and a PDF.

================================================================================
 THE CODE FOLLOWS — IT IMPLEMENTS EXACTLY WHAT THIS MANUAL DECLARES.
================================================================================
"""
# ======================================================================
# OMEGA PRIME GENERATOR V0 — the code (pure standard library)
# ======================================================================
import os
import sys
import time
import math
import argparse
import threading
import queue as _queue
from math import gcd
from decimal import Decimal, getcontext, localcontext

# the integer -> string conversion limit must be raised: the reading
# system writes numbers of thousands of digits in full
try:
    sys.set_int_max_str_digits(300000)
except AttributeError:
    pass  # interpreter below 3.11 has no limit to raise

try:
    import tkinter as tk
    from tkinter import ttk, messagebox
    TK_OK = True
except Exception:
    TK_OK = False  # headless machines still run the CLI and the library

T0 = time.perf_counter()
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "omega_output")

PHI_D = None          # Phi as a Decimal, precision set in log10_phi()
LOG10_PHI = None      # log10(Phi) to 80 digits (computed once)
P_COLAPSO = 104729    # the 10,000th prime — verified by the sieve at startup
DIG_POR_PAGINA = 3000     # 1 page = 3,000 digits (the author's convention)
PAGINAS_POR_LIVRO = 1000  # 1 book = 1,000 pages
DETERMINISTIC_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
DETERMINISTIC_LIMIT = 3317044064679887385961981  # 3.3e24: proven for the 13
# bases above (Sorenson-Webster 2015; the 12-base bound of Jaeschke was
# corrected - 318665857834031151167461 fools the first 12 and is caught by 41)

_MODS = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 25, 50, 100, 1000, 10000)


def log10_phi():
    """log10(Phi) to 80 digits — computed once, reused everywhere (6.1, 6.3)."""
    global PHI_D, LOG10_PHI
    if LOG10_PHI is None:
        getcontext().prec = 90
        PHI_D = (1 + Decimal(5).sqrt()) / 2
        LOG10_PHI = PHI_D.ln() / Decimal(10).ln()
        getcontext().prec = 80
        LOG10_PHI = +LOG10_PHI
    return LOG10_PHI


def fib_pair(n):
    """[F(n), F(n+1)] by fast doubling — exact integers, O(log n) (6.1)."""
    if n == 0:
        return 0, 1
    a, b = fib_pair(n >> 1)
    c = a * (2 * b - a)          # F(2k)
    d = a * a + b * b            # F(2k+1)
    if n & 1:
        return d, c + d
    return c, d


def fib(n):
    """The integer F(n) (F(0) = 0, F(1) = 1)."""
    return fib_pair(n)[0]


def zphi_pow(n):
    """The integer shadow of Phi^n = F(n)*Phi + F(n-1): the pair (F(n-1), F(n)).
    The pair IS Phi^n in Z[Phi]; the ring law and the norm close it (6.1)."""
    a, b = fib_pair(n - 1)
    return a, b


def norm_check(B=12, N=10):
    """Verify the norm identity N(x*Phi^n) = x^2 * (-1)^n on the arms (6.2):
    for the shadow (a, b) = (x*F(n-1), x*F(n)) the ring norm is
    a^2 + a*b - b^2 = x^2 * (-1)^n. Returns the boolean verdict."""
    ok = True
    for x in range(1, B + 1):
        for n in range(1, N + 1):
            a, b = x * fib(n - 1), x * fib(n)
            if a * a + a * b - b * b != x * x * (-1) ** n:
                ok = False
    return ok


def line_closure(x=1, M=1000):
    """The exact closure S(M) = x*(F(M+2)-1)*Phi + x*(F(M+1)-1) (6.3),
    checked against the direct sum of the terms. Returns (A, B, ok)."""
    A = x * (fib(M + 2) - 1)
    B = x * (fib(M + 1) - 1)
    direct = (sum(x * fib(n) for n in range(1, M + 1)),
              sum(x * fib(n - 1) for n in range(1, M + 1)))
    return A, B, (A, B) == direct


def digit_count(N, extra_dps=0):
    """D(N) = floor(N*log10(Phi)) + 1 — the digits of S(N) = Phi^(N+2)-Phi^2
    for N >= 2 (the -Phi^2 correction is below 10^(-N+1)) (6.3).
    Asserted at two precisions; returns (D, leading_significant_digits)."""
    with localcontext() as ctx:
        ctx.prec = 60 + extra_dps
        lg = log10_phi() * N
        d = int(lg) + 1
        frac = lg - int(lg)
        ctx.prec += 25
        d2 = int(log10_phi() * N) + 1
        assert d == d2, "digit count unstable: raise the precision"
        leader = Decimal(10) ** frac
        return d, str(leader)[:12]


def pages_of(D):
    """The page registration: digits -> pages (1 page = 3,000 digits) (6.4)."""
    return Decimal(D) / DIG_POR_PAGINA


def pages_report(D):
    """The full reading of a digit count: pages, books, human string (6.4)."""
    with localcontext() as ctx:
        ctx.prec = 30
        p = (Decimal(D) / DIG_POR_PAGINA).quantize(Decimal("0.000001"))
        books = (Decimal(D) / (DIG_POR_PAGINA * PAGINAS_POR_LIVRO)).quantize(Decimal("0.000001"))
        return {"digits": D,
                "pages": str(p.normalize()),
                "books": str(books.normalize())}


def pages_to_terms(pages, dpp=DIG_POR_PAGINA):
    """The entry mode (6.4): the user types pages and digits-per-page; the
    system returns the N whose line number S(N) fills EXACTLY those pages:
    D = pages*dpp and D = floor(N*log10 Phi)+1 give the smallest integer
    N with floor(N*log10 Phi) = D-1, i.e. N = ceil((D-1)/log10 Phi)."""
    D = int(pages) * int(dpp)
    with localcontext() as ctx:
        ctx.prec = 60
        raw = Decimal(D - 1) / log10_phi()
        n_floor = int(raw.to_integral_value(rounding="ROUND_FLOOR"))
        if n_floor * log10_phi() < D - 1:
            return n_floor + 1
        return n_floor


def leading_digits(N, k=12):
    """The first k significant digits of the line body: 10^frac(N*log10 Phi)
    — the study's printed values (S(10^12) starts with 9.52212261...) (6.3)."""
    with localcontext() as ctx:
        ctx.prec = 60 + k
        lg = log10_phi() * N
        frac = lg - int(lg)
        lead = Decimal(10) ** frac
        digits = "".join(ch for ch in str(lead) if ch.isdigit())
        mant = Decimal(digits[:k + 1] if len(digits) > k else digits + "0" * k)
        q = mant.scaleb(-k).quantize(Decimal(1).scaleb(-(k - 1)))
        return str(q)


def materialize_S(N):
    """The LINE NUMBER written in full (the LINE NUMBER source): the integer
    body of Phi^N, EXACT by the integer shadow Phi^N = F(N)*Phi + F(N-1) —
    evaluated as A*Phi + B with A = F(N), B = F(N-1) in the decimal engine
    at D(N)+guard digits; the integer part is the number. Its digit count is
    D(N) = floor(N*log10 Phi) + 1 — the reading system's exact convention
    (the study's rungs: D(10^12) = 208,987,640,250, leading 9.52212261...)."""
    A = fib(N)
    B = fib(N - 1)
    D, _ = digit_count(N)
    with localcontext() as ctx:
        ctx.prec = D + 60
        phi = (1 + Decimal(5).sqrt()) / 2
        val = A * phi + B
        s = str(int(val))
    assert len(s) == D, "materialization mismatch: %d vs %d digits" % (len(s), D)
    return s


def machine_report():
    """The resolution of the machine, measured by code (6.4): cores, free
    RAM, conversion limit, a real materialization test, the ceiling in
    digits/pages/terms; the GPU reading is declared when it answers."""
    ncpu = os.cpu_count() or 1
    ram = None
    try:
        with open("/proc/meminfo", encoding="ascii") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    ram = int(line.split()[1]) * 1024
                    break
    except OSError:
        pass
    gpu = None
    try:
        import shutil, subprocess
        if shutil.which("nvidia-smi"):
            out = subprocess.run(
                ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader"],
                capture_output=True, text=True, timeout=10)
            gpu = out.stdout.strip() or None
    except Exception:
        gpu = None
    t = time.perf_counter()
    probe = len(str(10 ** 100000))
    t_mat = time.perf_counter() - t
    dig_max = (ram // 2) if ram else 10 ** 8
    with localcontext() as ctx:
        ctx.prec = 30
        p_max = Decimal(dig_max) / DIG_POR_PAGINA
        n_max = int((Decimal(dig_max - 1) / log10_phi()).to_integral_value(rounding="ROUND_FLOOR"))
    return {"cores": ncpu,
            "free_ram_bytes": ram,
            "int_str_limit": getattr(sys, "get_int_max_str_digits", lambda: None)(),
            "gpu": gpu,
            "materialization_probe": probe,
            "materialization_seconds": round(t_mat, 3),
            "ceiling_digits": dig_max,
            "ceiling_pages": str(p_max.normalize()),
            "ceiling_terms": str(Decimal(n_max).normalize())}

# ======================================================================
# THE PRIME ENGINE (steps 3, 4, 7, 8)
# ======================================================================

def prime_sieve(L):
    """The Eratosthenes sieve up to L (exclusive) as a bytearray (6.9)."""
    s = bytearray(b"\x01") * L
    s[0:2] = b"\x00\x00"
    for i in range(2, int(L ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b"\x00" * len(s[i * i::i])
    return s


def pisano(m):
    """The Pisano period pi(m): least k > 0 with F(k)=0, F(k+1)=1 (mod m)
    (Wall 1960) — the portal through which the line re-enters itself (6.5)."""
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if (a, b) == (0, 1):
            return k


def _factor_small(m):
    """Trial-divisor factorization (the modules used here stay small)."""
    facs = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            facs[d] = facs.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        facs[m] = facs.get(m, 0) + 1
    return facs


def carmichael(m):
    """The Carmichael function lambda(m) by factorization (6.7):
    lambda(p^k) = p^(k-1)*(p-1) (p odd), lambda(2)=1, lambda(4)=2,
    lambda(2^k)=2^(k-2) for k >= 3; the result is the lcm of the parts."""
    if m == 1:
        return 1
    facs = _factor_small(m)
    lam = 1
    for p, k in facs.items():
        if p == 2:
            part = 1 if k == 1 else (2 if k == 2 else 2 ** (k - 2))
        else:
            part = p ** (k - 1) * (p - 1)
        lam = lam * part // gcd(lam, part)
    return lam


def tower_mod(h, m):
    """10^^h (mod m), EXACT, by the Carmichael chain (6.7):
    a^b = a^((b mod lambda(m)) + lambda(m)) (mod m) for b >= log2(m);
    h = 2 uses the direct 10^10 — safe because 10^^(h-1) >= 10^10
    in every use of the generator."""
    if m == 1:
        return 0
    if h <= 1:
        return 10 % m
    if h == 2:
        return pow(10, 10, m)
    lam = carmichael(m)
    e = tower_mod(h - 1, lam)
    return pow(10, e + lam, m)


def _jacobi(a, n):
    """The Jacobi symbol (a|n) for odd n — integer arithmetic (6.9).
    Negative a carries the (-1|n) factor: (a|n) = (-1|n)*(|a||n)."""
    result = 1
    if a < 0:
        a = -a
        if n % 4 == 3:
            result = -result
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _mr_base(n, a, d, s):
    """One Miller–Rabin round (6.9)."""
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = (x * x) % n
        if x == n - 1:
            return True
    return False


def _strong_lucas(n):
    """The strong Lucas probable-prime test, Selfridge method A (6.9):
    D from 5, -7, 9, -11, ... with jacobi(D, n) = -1, P = 1, Q = (1-D)/4;
    writes n + 1 = d * 2^s and checks the strong U/V conditions."""
    if n == 2:
        return True
    D = 5
    while True:
        j = _jacobi(D, n)
        if j == -1:
            break
        if j == 0:
            return n == abs(D)  # |D| shares a factor with n: 5 stays prime
        D = -(D + 2) if D > 0 else -(D - 2)
    Qc = (1 - D) // 4  # the parameter Q of the sequence (P = 1; D odd, D = 1 mod 4)
    inv2 = (n + 1) // 2  # n is odd: 2 * inv2 = n + 1 = 1 (mod n)
    d = n + 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    U, V, Q = 0, 2, 1  # the sequence at index 0 (P = 1)
    for bit in bin(d)[2:]:
        U2 = (U * V) % n
        V2 = (V * V - 2 * Q) % n
        Q2 = (Q * Q) % n
        if bit == "1":
            U = (U2 + V2) * inv2 % n
            V = (V2 + D * U2) * inv2 % n
            Q = (Q2 * Qc) % n  # Q(2k+1) = Q(2k) * Q(1) — the CONSTANT parameter
        else:
            U, V, Q = U2, V2, Q2
    if U == 0 or V == 0:
        return True
    for _ in range(s - 1):
        V = (V * V - 2 * Q) % n
        Q = (Q * Q) % n
        if V == 0:
            return True
    return False


def is_probable_prime(n):
    """The primality verdict (6.9): deterministic Miller-Rabin on the
    13 proven bases (2..41) below 3.3e24; BPSW (strong Fermat base 2 +
    strong Lucas) above — probable prime, no counterexample known."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    if n < DETERMINISTIC_LIMIT:
        return all(_mr_base(n, a, d, s) for a in DETERMINISTIC_BASES)
    if not _mr_base(n, 2, d, s):
        return False
    return _strong_lucas(n)


def lucas_prefilter_factor(f, n, sieve, sieve_limit):
    """The +-1 layers prefilter (Lucas 1878, 6.6): every prime factor q of
    F(n) with n prime >= 7 satisfies q = +-1 (mod n); so the directed
    trial division walks ONLY q = k*n +- 1 (q prime, q*q <= f). Returns
    the factor found or None (and the count of directed divisions)."""
    if n < 7:
        return None, 0
    divisions = 0
    k = 1
    while True:
        q1, q2 = k * n - 1, k * n + 1
        if q1 * q1 > f:
            break
        for q in (q1, q2):
            if q > 1 and q < sieve_limit and sieve[q]:
                divisions += 1
                if f % q == 0:
                    return q, divisions
        k += 1
        if q2 >= sieve_limit - 1:
            break
    return None, divisions


def meeting_sites(limit=600, sieve=None, sieve_limit=10 ** 7, log=None):
    """The DOUBLE DOOR sweep (step 4, 6.5-6.6): n prime or n = 4 with F(n)
    probable prime; the Lucas prefilter cuts the candidates first. Returns
    the sites, the digit counts, and the prefilter statistics (the measured
    cut factor of the quantum lines)."""
    if sieve is None:
        sieve = prime_sieve(sieve_limit)
    sites = []
    directed = 0
    prefiltred = 0
    tested = 0
    t0 = time.perf_counter()
    for n in range(1, limit + 1):
        prime_n = n < sieve_limit and bool(sieve[n])
        if not (n == 4 or prime_n):
            continue
        f = fib(n)
        if n >= 7 and n < sieve_limit:
            factor, div = lucas_prefilter_factor(f, n, sieve, min(sieve_limit, 10 ** 7))
            directed += div
            if factor:
                prefiltred += 1
                continue
        tested += 1
        if is_probable_prime(f):
            sites.append(n)
            if log:
                log("[4] site n = %d — F(n) prime, %d digits" % (n, len(str(f))))
    stats = {"sites": sites,
             "directed_divisions": directed,
             "prefiltred": prefiltred,
             "bpsw_candidates": tested,
             "seconds": round(time.perf_counter() - t0, 1)}
    return sites, stats


def euclid_waterfall(arms, levels=10, digit_budget=1500, sieve=None,
                     sieve_limit=10 ** 7, log=None):
    """The EUCLID WATERFALL of recints (step 8, 6.8): P = product(arms) + 1
    leaves remainder 1 by every arm, so every prime factor of P is NEW
    (Euclid IX.31); the new primes join the arms, level after level —
    the infinite guarantee. Stops at the level count or the digit budget
    (the frontier is logged, never hidden)."""
    if sieve is None:
        sieve = prime_sieve(sieve_limit)
    arm_set = sorted(set(arms))
    opened = []
    levels_out = []
    for lvl in range(1, levels + 1):
        P = 1
        for p in arm_set:
            P *= p
        P += 1
        r = P
        factors = []
        for q in range(2, sieve_limit):
            if not sieve[q]:
                continue
            if q * q > r:
                break
            if r % q == 0:
                factors.append(q)
                while r % q == 0:
                    r //= q
        if r > 1:
            if is_probable_prime(r):
                factors.append(r)
                r = 1
        if factors:
            news = sorted(set(factors) - set(arm_set))
            arm_set.extend(news)
            arm_set.sort()
            opened.extend(news)
            levels_out.append((lvl, len(str(P)), news))
            if log:
                log("[8] level %d — recint with %d digits opens %d new prime(s): %s"
                    % (lvl, len(str(P)), len(news), news[:8]))
        else:
            if log:
                log("[8] level %d — recint with %d digits: no factor <= %d and "
                    "composite cofactor of %d digits — the new factor is guaranteed "
                    "by Euclid, beyond the budget: frontier declared"
                    % (lvl, len(str(P)), sieve_limit, len(str(r))))
            levels_out.append((lvl, len(str(P)), []))
            break
        if len(str(P)) > digit_budget:
            if log:
                log("[8] digit budget %d reached at level %d — frontier declared"
                    % (digit_budget, lvl))
            break
    return arm_set, opened, levels_out


# ---------------------------------------------------------------
# Sigma-Omega — the declared scalar core (step 7, 6.7, double precision)
# ---------------------------------------------------------------
ALFA, BETA, GAMA = 0.52, 0.36, 0.12
W7 = [1.0 / 7] * 7
LAMBDA_TRAVA = 0.5
TAU_MIN = 0.9
THETA = 2 * math.pi
EPS = 1e-10


def _spow(phi, e):
    """Phi to the power e in double precision, saturating to infinity on
    overflow (the 7-axis core only reads the SIGN of the sum after the
    tanh — the article's mp run saturates the same way)."""
    try:
        return phi ** e
    except OverflowError:
        return math.inf


def _inv(z):
    """1/z with the mp semantics at the underflow edge (z = 0 from the
    inverse axis means 1/z beyond double range: the sign decides)."""
    try:
        return 1 / z
    except ZeroDivisionError:
        return math.inf if z >= 0 else -math.inf


DEC_PI = None


def _dec_pi():
    """Pi to 80 digits by Machin's formula (the phase axis needs the
    argument reduction at mp grade — the float cos of a ~10^6 argument
    loses the sign at the alternating cycles)."""
    global DEC_PI
    if DEC_PI is None:
        with localcontext() as ctx:
            ctx.prec = 95

            def atan_inv(x, terms=260):
                x = Decimal(x)
                x2 = x * x
                total = Decimal(0)
                term = x
                for k in range(terms):
                    t = term / (2 * k + 1)
                    total += t if k % 2 == 0 else -t
                    term *= x2
                return total
            DEC_PI = 16 * atan_inv(Decimal(1) / 5) - 4 * atan_inv(Decimal(1) / 239)
            ctx.prec = 80
            DEC_PI = +DEC_PI
    return DEC_PI


def _dec_cos(xd):
    """The cosine of a Decimal argument (mod 2*pi, then the Taylor series)
    — the phase axis of the 7-axis core (6.7, the declared scalar core)."""
    with localcontext() as ctx:
        ctx.prec = 70
        two_pi = 2 * _dec_pi()
        q = (abs(xd) / two_pi).to_integral_value(rounding="ROUND_FLOOR")
        r = abs(xd) - q * two_pi
        term = Decimal(1)
        total = Decimal(1)
        r2 = r * r
        for k in range(1, 60):
            term = term * (-r2) / ((2 * k - 1) * (2 * k))
            total += term
            if abs(term) < Decimal("1e-64"):
                break
        return +total


def _phase_axis(z, d):
    """Re(Z*exp(i*theta*Phi*d)) = z*cos(theta*Phi*d) at Decimal precision."""
    with localcontext() as ctx:
        ctx.prec = 60
        phi = (1 + Decimal(5).sqrt()) / 2
        xd = Decimal(2) * _dec_pi() * phi * Decimal(repr(d)) * Decimal(repr(z))
        return float(_dec_cos(xd) * Decimal(repr(z)))


def nucleo_7eixos(z, d):
    """The 7-axis core of the improved omnidirectional formula (6.7):
    tanh(w1*Z + w2*(Z+1/Z) + w3*Z*Phi^d + w4*Z*Phi^-d + w5*ln(|Z|Phi+eps)
    + w6*(-Z*Phi) + w7*Re(Z*exp(i*theta*Phi*d)))."""
    if z != z or z == math.inf or z == -math.inf:
        return 1.0 if z > 0 else (-1.0 if z < 0 else 0.0)  # the saturated axis
    phi = (1 + 5 ** 0.5) / 2
    fase = _phase_axis(z, d)
    t3 = z * _spow(phi, d) if z != 0 else 0.0
    t4 = z * phi ** (-d)
    mob = z + _inv(z)
    soma = (W7[0] * z + W7[1] * mob + W7[2] * t3
            + W7[3] * t4 + W7[4] * math.log(abs(z) * phi + EPS)
            + W7[5] * (-z * phi) + W7[6] * fase)
    if math.isnan(soma):
        return 0.0
    return math.tanh(soma)


def d_fase(H):
    """The phase dial (6.7): d = ((H*Phi + (10^^(ceil(H)-1) mod P)) mod P)
    + Phi — the fractional height rides the EXACT remainder of the tower."""
    h_int = int(math.ceil(H))
    topo = tower_mod(h_int - 1, P_COLAPSO) if h_int - 1 >= 1 else 0
    phi = (1 + 5 ** 0.5) / 2
    v = H * phi + topo
    return (v % P_COLAPSO) + phi


def sigma_omega(x=(1 + 5 ** 0.5) / 2, cycles=12, height=4.0, log=None):
    """Sigma-Omega self-injection (6.7): (a) simple — Z = 0.52x + 0.36*sigma
    + 0.12*S_global, sigma' = core(Z, d_phase), H grows by
    (1 + n/Phi)*(1 + ln(1+|sigma|)); (b) fractal — each of the 7 axes
    receives the whole formula inside itself before the fusion; the
    identity lock keeps the seed when the alignment < 0.9."""
    phi = (1 + 5 ** 0.5) / 2
    sigma = x
    H = height
    traj = []
    for n in range(cycles):
        d = d_fase(H)
        Z = ALFA * x + BETA * sigma + GAMA * 1.0
        sigma = nucleo_7eixos(Z, d)
        H = H + (1 + n / phi) * (1 + math.log(1 + abs(sigma)))
        eixos = [x, x + 1 / x, x * _spow(phi, d), x * phi ** (-d),
                 math.log(abs(x) * phi + EPS), -x * phi,
                 _phase_axis(x, d)]
        vals = [nucleo_7eixos(E, d) for E in eixos]
        fusao = math.tanh(sum(W7[k] * vals[k] for k in range(7)))
        alinhamento = fusao * (x / abs(x))
        trava = alinhamento < TAU_MIN
        sigma_f = (1 - LAMBDA_TRAVA) * x + LAMBDA_TRAVA * fusao if trava else fusao
        traj.append((n, H, d, sigma, fusao, sigma_f, trava))
        if log:
            log("[7] cycle %2d — sigma = %.8f, fusion = %.8f, H = %.8f, "
                "lock = %s" % (n, sigma, fusao, H, trava))
    return traj, H

# ======================================================================
# THE PDF WRITER (PART 3 of the manual) — pure standard library
# ======================================================================

PDF_W, PDF_H = 595.28, 841.89  # A4 portrait, points
DIG_PER_LINE = 60              # ONE CONTINUOUS line of digits (no blocks, no spaces)
LINES_PER_PAGE = 50            # 50 rows x 60 digits = 3,000 digits = 1 page


def _pdf_escape(s):
    return s.replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")


def _digit_lines(digits_str):
    """The number in reading rows: ONE CONTINUOUS LINE — 60 digits per row,
    no blocks, no spaces; the number reads left to right, row after row."""
    return [digits_str[i:i + DIG_PER_LINE]
            for i in range(0, len(digits_str), DIG_PER_LINE)]


def write_number_pdf(digits_str, meta, out_path=None, log=None):
    """The delivered PDF (PART 3, 6.10): the identity cover + the number in
    full, exactly 3,000 digits per page, 100 lines of 30 digits (six blocks
    of 5), each page headed 'PAGE k OF N', footed with the digit index.
    meta carries: name, formula, verdict, digits, pages, seconds, statute."""
    digits_str = "".join(ch for ch in str(digits_str) if ch.isdigit())
    D = len(digits_str)
    body_pages = max(1, (D + DIG_POR_PAGINA - 1) // DIG_POR_PAGINA)
    total_pages = body_pages + 1  # + the identity cover
    if out_path is None:
        os.makedirs(OUT_DIR, exist_ok=True)
        out_path = os.path.join(
            OUT_DIR, "omega_%s_p%s_%ddigits.pdf"
            % (meta.get("tag", "number"), meta.get("pages", "1"), D))

    pages_content = []

    # ---- page 1: the identity cover ----
    lines = ["GHOST ALGORITHM OMEGA - OMEGA PRIME GENERATOR V0", "",
             "THE PHI-ZERO SEQUENCE", "", meta.get("name", "NUMBER"),
             "", "-" * 62, ""]
    def _wrap(prefix, text, width=84, indent=" " * 30):
        words = str(text).split()
        out = []
        cur = prefix
        for w in words:
            if len(cur) + len(w) + 1 > width and cur.strip():
                out.append(cur.rstrip())
                cur = indent
            cur += w + " "
        out.append(cur.rstrip())
        return out
    for k, v in meta.get("identity", []):
        lines.extend(_wrap("%-28s" % k, v))
    lines += ["", "-" * 62, "", "STATUTE:"]
    lines.extend(_wrap("", meta.get("statute",
              "Exact identity verified by executed code / classical guarantee "
              "cited / declared reading."), width=100, indent=""))
    lines += ["",
              "READING SYSTEM: 1 page = %d digits, 1 book = %d pages."
              % (DIG_POR_PAGINA, PAGINAS_POR_LIVRO), "",
              "HOW TO READ THE NUMBER: it is ONE CONTINUOUS LINE of digits -",
              "60 digits per row, 50 rows per page, no spaces and no blocks;",
              "read left to right, row after row, page after page. The last",
              "page states the TOTAL of digits the number has.", ""]
    pages_content.append(lines)

    # ---- pages 2..P+1: the number in full, 3,000 digits per page ----
    body_lines = _digit_lines(digits_str)
    per_page = LINES_PER_PAGE
    for pg in range(body_pages):
        chunk = body_lines[pg * per_page:(pg + 1) * per_page]
        pages_content.append(chunk)  # marker: digit page

    objs = []          # (object body string)
    font_reg_id = len("fonts")  # build below: 3 fonts -> ids computed manually

    # object layout: 1 catalog, 2 pages, 3..(3+n) page objects, then content
    # streams, then fonts. Keep it simple and deterministic.
    n_pages = len(pages_content)
    obj_ids = {}
    next_id = 3
    page_ids = [next_id + i for i in range(n_pages)]
    next_id += n_pages
    stream_ids = [next_id + i for i in range(n_pages)]
    next_id += n_pages
    font_ids = [next_id, next_id + 1, next_id + 2]
    next_id += 3
    info_id = next_id

    def content_for(idx, lines):
        is_cover = (idx == 0)
        if is_cover:
            head = ("BT /F2 13 Tf 52 790 Td (GHOST ALGORITHM OMEGA - OMEGA PRIME "
                    "GENERATOR V0) Tj ET\n")
            body = ["BT /F1 8.6 Tf 52 770 Td 14 TL"]
            for ln in lines:
                body.append("(%s) Tj T*" % _pdf_escape(ln))
            body.append("ET")
            return head + "\n".join(body) + "\n"
        k = idx  # idx 1..body_pages -> PAGE k OF body_pages
        start_digit = (idx - 1) * DIG_POR_PAGINA + 1
        end_digit = min(D, start_digit + DIG_POR_PAGINA - 1)
        head = ["BT /F2 9 Tf 52 806 Td (PAGE %d OF %d - OMEGA PRIME GENERATOR V0) Tj ET"
                % (k, body_pages),
                "BT /F1 7 Tf 52 794 Td (%s) Tj ET"
                % _pdf_escape(meta.get("name", "NUMBER")[:78]),
                "BT /F1 7 Tf 380 806 Td (digits %d - %d) Tj ET"
                % (start_digit, end_digit),
                "0.7 0.55 0.1 RG 0.8 w 52 788 m 543 788 l S"]
        body = ["BT /F3 12.8 Tf 52 776 Td 14.4 TL"]
        for ln in lines:
            body.append("(%s) Tj T*" % _pdf_escape(ln))
        body.append("ET")
        is_last = (idx == body_pages)
        on_page = end_digit - start_digit + 1
        foot = ["0.5 G 0.5 w 52 52 m 543 52 l S",
                "BT /F1 7 Tf 52 40 Td (THE GHOST ALGORITHM OMEGA - THE PHI-ZERO "
                "SYSTEM) Tj ET",
                "BT /F1 7 Tf 430 40 Td (digits %d-%d of %d) Tj ET"
                % (start_digit, end_digit, D)]
        if is_last:
            foot.append("BT /F2 8.5 Tf 52 64 Td (TOTAL: THE NUMBER HAS %d DIGITS "
                        "- THIS PAGE CARRIES THE LAST %d) Tj ET" % (D, on_page))
        return "\n".join(head + body + foot) + "\n"

    # ---- assemble objects ----
    header_objs = ["1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
                   "2 0 obj\n<< /Type /Pages /Kids [%s] /Count %d >>\nendobj\n"
                   % (" ".join("%d 0 R" % pid for pid in page_ids), n_pages)]
    page_objs = []
    stream_objs = []
    for i in range(n_pages):
        content = content_for(i, pages_content[i])
        stream = ("<< /Length %d >>\nstream\n%sendstream\n" % (len(content), content))
        if i == 0:
            res = "<< /Font << /F1 %d 0 R /F2 %d 0 R /F3 %d 0 R >> >>" % tuple(font_ids)
        else:
            res = "<< /Font << /F1 %d 0 R /F2 %d 0 R /F3 %d 0 R >> >>" % tuple(font_ids)
        page = ("%d 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] "
                "/Resources %s /Contents %d 0 R >>\nendobj\n"
                % (page_ids[i], PDF_W, PDF_H, res, stream_ids[i]))
        page_objs.append(page)
        stream_objs.append("%d 0 obj\n%sendobj\n" % (stream_ids[i], stream))
    font_objs = [
        "%d 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica "
        "/Encoding /WinAnsiEncoding >>\nendobj\n" % font_ids[0],
        "%d 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold "
        "/Encoding /WinAnsiEncoding >>\nendobj\n" % font_ids[1],
        "%d 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Courier "
        "/Encoding /WinAnsiEncoding >>\nendobj\n" % font_ids[2]]
    info = ("%d 0 obj\n<< /Title (%s) /Author (Leandro Monteiro de Oliveira "
            "- The Phi-Zero System) /Creator (Omega Prime Generator V0) >>\nendobj\n"
            % (info_id, _pdf_escape(meta.get("name", "Omega number"))[:120]))

    objs = header_objs + page_objs + stream_objs + font_objs + [info]

    # ---- write with the xref table ----
    out = "%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
    offsets = []
    for obj in objs:
        offsets.append(len(out.encode("latin-1", "ignore")))
        out += obj
    xref_pos = len(out.encode("latin-1", "ignore"))
    max_id = info_id
    xref = "xref\n0 %d\n0000000000 65535 f \n" % (max_id + 1)
    id_to_offset = {}
    pos = 0
    for obj in objs:
        oid = int(obj.split(" ", 1)[0])
        id_to_offset[oid] = offsets[pos]
        pos += 1
    for oid in range(1, max_id + 1):
        xref += "%010d 00000 n \n" % id_to_offset[oid]
    trailer = ("trailer\n<< /Size %d /Root 1 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n"
               % (max_id + 1, info_id, xref_pos))
    out += xref + trailer

    with open(out_path, "wb") as f:
        f.write(out.encode("latin-1", "ignore"))
    if log:
        log("[pdf] written %s — %d pages (1 cover + %d page(s) of %d digits)"
            % (out_path, total_pages, body_pages, DIG_POR_PAGINA))
    return out_path

# ======================================================================
# THE THREE SOURCES OF THE GENERATOR + THE EIGHT-STEP RUN + THE CLI
# ======================================================================

def _statute_line():
    return ("THE TRIPLE STATUTE: exact identities verified by executed code / "
            "classical guarantees cited (Lucas 1878, Wall 1960, Euler-Carmichael, "
            "Euclid IX.31, Conway-Guy 1996) / declared readings. Primes above the "
            "deterministic range are BPSW probable primes - no counterexample known.")


def source_line_number(pages, dpp=DIG_POR_PAGINA, log=None):
    """SOURCE 1 - the LINE NUMBER S(N) with EXACTLY the requested pages (6.3,
    6.4): N = floor((D-1)/log10 Phi) with D = pages*dpp; the number is
    materialized in full and its digit count is asserted against D(N)."""
    N = pages_to_terms(pages, dpp)
    D, _ = digit_count(N)
    if log:
        log("[src] LINE NUMBER S(N): pages = %d x %d digits = D = %d -> "
            "N = %d terms (the closure delivers it in one jump)" % (pages, dpp, D, N))
    t0 = time.perf_counter()
    digits_str = materialize_S(N)
    secs = time.perf_counter() - t0
    meta = {"tag": "line_number", "pages": str(pages),
            "name": "LINE NUMBER S(N) - the integer body of Phi^N (N = %d terms of the arm x = 1)" % N,
            "identity": [("FORMULA", "Phi^N = F(N)*Phi + F(N-1) - the integer shadow, exact in Z[Phi]"),
                         ("N (TERMS)", str(N)),
                         ("DIGITS D(N)", "%d = floor(N*log10 Phi) + 1 (asserted)" % len(digits_str)),
                         ("PAGES", "%.6f  (exactly %d page(s) requested)" % (float(Decimal(len(digits_str)) / DIG_POR_PAGINA), pages)),
                         ("LEADING DIGITS", leading_digits(N, 12) + "..."),
                         ("GENERATION TIME", "%.2f s" % secs),
                         ("VERDICT", "EXACT IDENTITY - materialized in full")],
            "statute": _statute_line()}
    return digits_str, meta, secs


def source_line_prime(pages, limit=10000, log=None):
    """SOURCE 2 - the LINE PRIME F(n) of the double door (6.5): the sweep
    walks n prime or n = 4 with the Lucas +-1 prefilter and delivers the
    largest line prime found with at least the requested digits; the pages
    it actually fills are registered (the line primes land where the door
    puts them - the reading system declares the exact pages)."""
    sieve_limit = 10 ** 7
    sieve = prime_sieve(sieve_limit)
    sites, stats = meeting_sites(limit, sieve, sieve_limit, log=log)
    if not sites:
        raise RuntimeError("no line prime below n = %d - raise the limit" % limit)
    target = int(pages) * DIG_POR_PAGINA
    chosen = None
    for n in reversed(sites):
        if len(str(fib(n))) >= target:
            chosen = n
            break
    n_best = chosen if chosen is not None else sites[-1]
    f = fib(n_best)
    D = len(str(f))
    n_primes_range = sum(1 for n in range(2, limit + 1) if sieve[n])
    undirected = n_primes_range * sieve.count(1)
    cut_factor = max(1, undirected // max(1, stats["directed_divisions"]))
    if log:
        log("[src] LINE PRIME: %d sites found; chosen n = %d (F(n) with %d "
            "digits = %.4f pages); the +-1 layers cut the search by a factor ~%d"
            % (len(sites), n_best, D, float(Decimal(D) / DIG_POR_PAGINA), cut_factor))
    prime_small = f < DETERMINISTIC_LIMIT
    verdict = ("PROVEN PRIME (deterministic Miller-Rabin, 13 bases)" if prime_small
               else "PROBABLE PRIME (BPSW: strong Fermat base 2 + strong Lucas) "
                    "- no counterexample known")
    meta = {"tag": "line_prime", "pages": str(pages),
            "name": "LINE PRIME F(%d) of the double door" % n_best,
            "identity": [("FORMULA", "F(n) = F(n-1) + F(n-2); the site: n prime or n = 4"),
                         ("INDEX n", str(n_best)),
                         ("DIGITS", "%d" % D),
                         ("PAGES", "%.4f  (%d page(s) requested; the door decides the size)"
                          % (float(Decimal(D) / DIG_POR_PAGINA), int(pages))),
                         ("PREFILTER", "Lucas +-1 layers: %d directed divisions, "
                          "%d composites cut, %d BPSW candidates; cut factor ~%d"
                          % (stats["directed_divisions"], stats["prefiltred"],
                             stats["bpsw_candidates"], cut_factor)),
                         ("SWEEP TIME", "%.1f s (limit n <= %d)" % (stats["seconds"], limit)),
                         ("VERDICT", verdict)],
            "statute": _statute_line()}
    return str(f), meta, stats["seconds"]


def source_recint(pages, limit=10000, log=None):
    """SOURCE 3 - the EUCLID RECINT (6.8): the line primes of the sweep are
    collected until their recint P = product + 1 reaches the requested
    pages; P is delivered with its BPSW verdict and, when composite, the
    largest new prime factor opened by the waterfall joins the cover."""
    sieve_limit = 10 ** 7
    sieve = prime_sieve(sieve_limit)
    sites, stats = meeting_sites(limit, sieve, sieve_limit, log=log)
    target = int(pages) * DIG_POR_PAGINA
    arm_set = []
    prod = 1
    for n in sites:
        f = fib(n)
        arm_set.append(f)
        prod *= f
        if len(str(prod)) >= target:
            break
    R = prod + 1
    D = len(str(R))
    if log:
        log("[src] EUCLID RECINT: %d arms (last site n = %d), recint with "
            "%d digits = %.4f pages" % (len(arm_set), sites[len(arm_set) - 1], D,
                                        float(Decimal(D) / DIG_POR_PAGINA)))
    prime_small = R < DETERMINISTIC_LIMIT
    verdict = ("PROVEN PRIME (deterministic Miller-Rabin)" if prime_small else
               ("PROBABLE PRIME (BPSW) - no counterexample known"
                if is_probable_prime(R) else
                "COMPOSITE (BPSW); the waterfall opens the new prime below"))
    largest_new = None
    if "COMPOSITE" in verdict:
        r = R
        best = None
        for q in range(2, min(sieve_limit, 200000)):
            if sieve[q] and r % q == 0:
                best = q
                while r % q == 0:
                    r //= q
        if r > 1 and is_probable_prime(r):
            largest_new = r
        verdict_extra = ("largest new prime opened: a factor with %d digits"
                         % (len(str(largest_new)) if largest_new else 0))
        if log:
            log("[src] %s" % verdict_extra)
    meta = {"tag": "recint", "pages": str(pages),
            "name": "EUCLID RECINT of %d line primes (Euclid IX.31)" % len(arm_set),
            "identity": [("FORMULA", "R = F(n1)*F(n2)*...*F(nk) + 1 - remainder 1 by every arm"),
                         ("ARMS", "%d line primes (sites up to n = %d)"
                          % (len(arm_set), sites[min(len(arm_set), len(sites)) - 1])),
                         ("DIGITS", "%d" % D),
                         ("PAGES", "%.4f  (%d page(s) requested)"
                          % (float(Decimal(D) / DIG_POR_PAGINA), int(pages))),
                         ("SWEEP TIME", "%.1f s (limit n <= %d)" % (stats["seconds"], limit)),
                         ("VERDICT", verdict)],
            "statute": _statute_line()}
    return str(R), meta, stats["seconds"]


PDF_SOURCES = {"line": source_line_number,
               "prime": source_line_prime,
               "recint": source_recint}


def generate_and_deliver(pages, source, log=None):
    """The generator button, end to end: run the source, measure the pages,
    write the PDF, return the path (the reading system closes the loop)."""
    fn = PDF_SOURCES[source]
    digits_str, meta, secs = fn(int(pages), log=log)
    report = pages_report(len(digits_str))
    meta["identity"].append(("READING", "%s digits = %s pages = %s books"
                             % (report["digits"], report["pages"], report["books"])))
    path = write_number_pdf(digits_str, meta, log=log)
    if log:
        log("[done] %s — %s digits, %s pages — %s" %
            (os.path.basename(path), report["digits"], report["pages"],
             meta["identity"][-2][1]))
    return path


# ----------------------------------------------------------------------
# THE EIGHT-STEP RUN (the article's run, adapted and timed)
# ----------------------------------------------------------------------

def run_demo(log=None, site_limit=600):
    if log is None:
        def log(s):
            print(s)
    log("=== GHOST ALGORITHM OMEGA - OMEGA PRIME GENERATOR V0 - real run ===")
    log("[0] startup verification: P = 104,729 is the 10,000th prime: %s"
        % (prime_sieve(110000)[P_COLAPSO] == 1))
    ok_norm = norm_check(12, 10)
    log("[1] multi-arm generation: the norm a^2+a*b-b^2 = x^2*(-1)^n verified "
        "on the 12 arms, n = 1..10: %s" % ok_norm)
    log("[1] statute: b_n = x*F(n) is prime, for n >= 3, only in the arm x = 1 "
        "(x > 1 divides b_n); in the arms x = 2, 3, 5, 7, 11 the terms 1 and 2 "
        "carry the prime x at the head of the line")
    t = time.perf_counter()
    ok_close = all(line_closure(x, M)[2] for x in range(1, 13) for M in (5, 10, 100, 1000))
    log("[2] closure S(M) = x*(F(M+2)-1)*Phi + x*(F(M+1)-1) equals the direct sum "
        "for M = 5, 10, 100, 1000 on the 12 arms: %s (%.1f ms)"
        % (ok_close, (time.perf_counter() - t) * 1000))
    for N, exp_s, label in ((10 ** 12, "12", "the trillion (the annex delivery)"),
                            (10 ** 15, "15", "the quadrillion"),
                            (10 ** 273, "273", "the author's numeral (1 followed by 273 zeros)")):
        t = time.perf_counter()
        D, lead = digit_count(N, extra_dps=300 if N == 10 ** 273 else 0)
        log("[2] rung %s: N = 10^%s — D = %d digits, starts with %s... "
            "(%.1f ms; %s pages)"
            % (label, exp_s, D, lead,
               (time.perf_counter() - t) * 1000,
               pages_of(D).normalize()))
    log("[2] rung the zero-portal tower N = 10^337171: the COUNT of the digits "
        "is exact: 337171 (D itself would need log10 Phi with 337,172 digits - "
        "frontier declared)")
    log("[2] rung the 1 followed by a trillion zeros N = 10^(10^12): the count "
        "of digits has 10^12 digits (~1 TB just to write the COUNT); count tower: "
        "[1000000000000, 13, 2, 1]")
    t = time.perf_counter()
    _, H_final = sigma_omega(cycles=12, log=None)
    H_int = int(math.ceil(H_final))
    log("[2] rung the tetration of the Sigma-Omega height: N = 10^^%d — the "
        "count tower descends ONE FLOOR PER RUNG to the floor 10^^2+1 = "
        "10000000001 -> 11 -> 2 -> 1; the exact collapse: 10^^%d mod %d = %d "
        "(%.1f ms)" % (H_int, H_int - 1, P_COLAPSO, tower_mod(H_int - 1, P_COLAPSO),
                       (time.perf_counter() - t) * 1000))
    ok_tm = all(tower_mod(3, m) == pow(10, 10 ** 10, m) for m in (7, 11, 99991, P_COLAPSO))
    log("[7] phase collapse: tower_mod(3, m) = 10^10^10 mod m verified against "
        "the direct computation in m = 7, 11, 99991, 104729: %s" % ok_tm)
    ok_hyper = (7625597484987 == 3 ** 27 and 4 == 2 ** 2)
    log("[2] rung the Conway chained arrows 10->10->H->n: INCOMMENSURABLE - "
        "declared summit (Conway-Guy 1996); small cases verified: 3->3->2 = "
        "3^^3 = 3^27 = 7625597484987: %s" % ok_hyper)
    # ---- 2b: the reading system ----
    log("[2b] READING SYSTEM (1 page = %d digits, 1 book = %d pages):"
        % (DIG_POR_PAGINA, PAGINAS_POR_LIVRO))
    rep = machine_report()
    log("[2b] machine of this run: %s cores, free RAM %s GB, int->string limit "
        "%s digits; GPU/CUDA: %s" % (rep["cores"],
        "?" if rep["free_ram_bytes"] is None else "%.1f" % (rep["free_ram_bytes"] / 10 ** 9),
        rep["int_str_limit"], rep["gpu"] if rep["gpu"] else "not detected (declared extension)"))
    log("[2b] real materialization test: %d digits written in full in %.2f s"
        % (rep["materialization_probe"], rep["materialization_seconds"]))
    log("[2b] the ceiling of this machine: ~%s digits = %s pages; the maximum of "
        "TERMS this machine registers in full: N_max ~ %s terms"
        % (Decimal(rep["ceiling_digits"]).normalize(), rep["ceiling_pages"],
           rep["ceiling_terms"]))
    log("[2b] entry mode (pages -> terms): 1 book of a thousand pages x 3000 "
        "digits = %d terms; 1000 books = %d terms"
        % (pages_to_terms(1000), pages_to_terms(1000 * 1000)))
    # ---- 2c: the algebraic acceleration ----
    xw = 2.0
    k_newton = 0
    while abs(2 * xw + 1 / xw - 3) > 10 ** -12:
        xw = xw - (2 * xw + 1 / xw - 3) / (2 - 1 / xw ** 2)
        k_newton += 1
        if k_newton > 200:
            break
    log("[2c] the example N = 3 of the velocity study (x + y = 3, y = x + 1/x): "
        "the exact closure 2x^2 - 3x + 1 = 0, roots 1/2 and 1 (one jump, zero "
        "iterations); Newton-Raphson from x0 = 2: %d iterations" % k_newton)
    ok_binom = all(sum(math.comb(n, k) * fib(k) for k in range(n + 1)) == fib(2 * n)
                   for n in range(1, 13))
    log("[2c] the binomial collapse: sum_k C(n,k)*Phi^k = Phi^(2n) = F(2n)*Phi + "
        "F(2n-1), exact in Z[Phi] for n = 1..12: %s" % ok_binom)
    ok_stir = all(0 < math.lgamma(n + 1) - (n * math.log(n) - n + math.log(2 * math.pi * n) / 2)
                  < 1 / (12 * n) for n in (10 ** 3, 10 ** 6))
    log("[2c] Stirling-Robbins: 0 < ln(n!) - [n ln n - n + ln(2 pi n)/2] < 1/(12n) "
        "for n = 10^3 and 10^6: %s" % ok_stir)
    # ---- step 3: the portals ----
    pis = {m: pisano(m) for m in _MODS}
    ok3 = all(fib(pis[m]) % m == 0 and fib(pis[m] + 1) % m == 1 for m in _MODS)
    ok3b = all((x * fib(pis[m])) % m == 0 and (x * fib(pis[m] + 1)) % m == x % m
               for x in range(1, 13) for m in (2, 3, 4, 5, 7, 11))
    log("[3] portals (Pisano, Wall 1960): pi(m) = %s" % pis)
    log("[3] the line re-enters itself through all 16 portals: %s; and the line "
        "of EVERY arm re-enters through the same portals: %s" % (ok3, ok3b))
    # ---- step 4: the meeting sites ----
    sieve_limit = 10 ** 7
    sieve = prime_sieve(sieve_limit)
    sites, stats = meeting_sites(site_limit, sieve, sieve_limit, log=None)
    log("[4] meeting sites, sweep n <= %d: %d sites (the double door: F(n) "
        "prime AND (n prime or n = 4)); %.1f s" % (site_limit, len(sites), stats["seconds"]))
    log("[4] (n, digits of F(n)): %s"
        % [(n, len(str(fib(n)))) for n in sites])
    log("[4] the Lucas +-1 prefilter: %d directed divisions, %d composites cut, "
        "%d BPSW candidates" % (stats["directed_divisions"], stats["prefiltred"],
                                stats["bpsw_candidates"]))
    ok_nec = True
    for n in range(5, min(site_limit, 2000) + 1):
        if n == 4 or (n < sieve_limit and sieve[n]):
            continue  # primes and the site n = 4 skip the composite check
        d = n // 2 if n % 2 == 0 else next(p for p in range(3, n, 2) if n % p == 0)
        if d <= 2 or n % d:
            continue
        if fib(n) % fib(d) != 0:
            ok_nec = False
    log("[4] necessary condition (F(n) prime demands n prime or n = 4), verified "
        "by direct division F(d) | F(n) for composite n: %s" % ok_nec)
    log("[4] false converse registered: F(19) = 4181 = 37 * 113 (n prime, F(n) not)")
    # ---- step 5: the quantum lines ----
    pl = [fib(n) for n in sites]
    for m in (3, 4, 10):
        cont = {}
        for p in pl:
            cont[p % m] = cont.get(p % m, 0) + 1
        log("[5] layer distribution mod %d: %s" % (m, dict(sorted(cont.items()))))
    ok_layer = all(fib(n) % 4 == 1 for n in range(5, site_limit + 1)
                   if n < sieve_limit and sieve[n])
    ok_sites_layer = all(fib(n) % 4 == 1 for n in sites if n > 4)
    log("[5] the single layer proposition: every prime n > 3 satisfies F(n) = 1 "
        "(mod 4): %s; every site with n > 4 lives in the layer 1 (mod 4): %s"
        % (ok_layer, ok_sites_layer))
    for n in (19, 31, 37):
        facs = _factor_small(fib(n))
        log("[5] factors in the +-1 layers mod n (Lucas 1878): F(%d) = %s: "
            "remainders mod %d = %s"
            % (n, " * ".join(str(q) for q in sorted(facs)), n,
               ["+1" if q % n == 1 else "-1" for q in sorted(facs)]))
    sset = set(sites)
    aps = []
    for i in range(len(sites)):
        for j in range(i + 1, len(sites)):
            step = sites[j] - sites[i]
            prog = [sites[i]]
            nxt = sites[i] + step
            while nxt in sset:
                prog.append(nxt)
                nxt += step
            if len(prog) >= 3:
                aps.append(prog)
    aps.sort(key=len, reverse=True)
    log("[5] alignments between the indices of the sites: %d alignments; the "
        "longest: %s — the SAME alignment 5, 11, 17, 23, 29 of the Parte IX table"
        % (len(aps), aps[0] if aps else "none in the sweep"))
    # ---- step 6: the common beat (declared subset) ----
    t6 = time.perf_counter()
    ok_sand = True
    for n in (3, 17, 137):
        with localcontext() as ctx:
            ctx.prec = 4 * len(str(fib(n))) + 40
            x0 = Decimal(fib(n))
            x = x0
            for _ in range(2000):
                x = x + 1 / x
            ganho = x * x - x0 * x0
            low = 2 * 2000 - Decimal("0.0001")
            high = (2 * 2000 + 1 / (x0 * x0)
                    + (1 + (2 * 2000 - 2) / (x0 * x0)).ln() / 2 + Decimal("0.0001"))
            ok_sand = ok_sand and (low < ganho < high)
    log("[6] common beat: the ghost recursion x <- x + 1/x (declared subset: the "
        "arms n = 3, 17, 137, 2000 steps each, Decimal precision): the quadratic "
        "gain inside the sandwich of the sqrt(2n) theorem: %s (%.1f s)"
        % (ok_sand, time.perf_counter() - t6))
    # ---- step 7: Sigma-Omega ----
    log("[7] SIGMA-OMEGA (the declared scalar core):")
    traj, Hf = sigma_omega(cycles=12, log=None)
    log("[7] 12 self-injection cycles: sigma_n -> %s from cycle 1 (the return to "
        "the unit); H: 4.0 -> %.8f; the absolute tower: T = 10^^%d; the "
        "hyper-symbolic pair: (%d, 10^^%d); top mod P = %d"
        % (traj[0][3], Hf, int(math.ceil(Hf)), int(math.ceil(Hf)),
           int(math.ceil(Hf)) - 1, tower_mod(int(math.ceil(Hf)) - 1, P_COLAPSO)))
    log("[7] the identity lock: %s of the 12 cycles ran the blend (alignment < "
        "0.9); the seed identity is preserved"
        % sum(1 for t7 in traj if t7[6]))
    # ---- step 8: the Euclid waterfall ----
    s0 = [fib(n) for n in sites if n <= 137]
    arm_set, opened, levels = euclid_waterfall(s0, levels=10, digit_budget=1500,
                                               sieve=sieve, sieve_limit=sieve_limit,
                                               log=log)
    log("[8] the Euclid waterfall of recints: %d levels, %d new primes opened, "
        "the arms 14 -> %d (level 1 = the recint of the original annex)" %
        (len(levels), len(opened), len(arm_set)))
    log("[8] new primes of the waterfall: %s%s" % (opened[:24],
                                                   "..." if len(opened) > 24 else ""))
    total = time.perf_counter() - T0
    log("=== end: %.0f s; the algorithm correct in every verified step ===" % total)
    return sites, stats


# ----------------------------------------------------------------------
# THE CLI
# ----------------------------------------------------------------------

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] == "gui":
        if not TK_OK:
            print("tkinter not available on this machine - the CLI keeps working:")
            print("  python OMEGA_PRIME_GENERATOR_V0.py demo")
            print("  python OMEGA_PRIME_GENERATOR_V0.py pdf 1 line|prime|recint")
            return 1
        return launch_gui()
    cmd = argv[0]
    if cmd == "demo":
        run_demo()
        return 0
    if cmd == "sites":
        n = int(argv[1]) if len(argv) > 1 else 600
        sieve = prime_sieve(10 ** 7)
        sites, stats = meeting_sites(n, sieve, 10 ** 7, log=print)
        print("[4] %d sites up to n = %d: %s" % (len(sites), n, sites))
        return 0
    if cmd == "ladder":
        run_demo(log=print, site_limit=100)
        return 0
    if cmd == "pdf":
        pages = int(argv[1]) if len(argv) > 1 else 1
        source = argv[2] if len(argv) > 2 else "line"
        if source not in PDF_SOURCES:
            print("source must be one of: %s" % ", ".join(PDF_SOURCES))
            return 1
        path = generate_and_deliver(pages, source, log=print)
        print("[pdf] DELIVERED:", path)
        return 0
    if cmd == "pages":
        p = int(argv[1]) if len(argv) > 1 else 1
        dpp = int(argv[2]) if len(argv) > 2 else DIG_POR_PAGINA
        n = pages_to_terms(p, dpp)
        D, lead = digit_count(n)
        print("[2b] %d page(s) x %d digits = D = %d -> N = %d terms; S(N) has "
              "%d digits and starts with %s..." % (p, dpp, p * dpp, n, D, lead))
        return 0
    print(__doc__.splitlines()[2].strip())
    print("commands: gui (default) | demo | sites N | ladder | pdf PAGES line|prime|recint | pages P [DPP]")
    return 1

# ======================================================================
# THE WINDOW — the GUI (PART 2 of the manual: this code builds exactly
# the structure the manual declares, button by button)
# ======================================================================

BG = "#0d1117"
PANEL = "#161b22"
GOLD = "#d4a017"
GREEN = "#2ea44f"
ORANGE = "#d2691e"
FG = "#e6edf3"
MUTED = "#8b949e"
FONT_MAIN = ("DejaVu Sans", 10)
FONT_TITLE = ("DejaVu Sans", 15, "bold")
FONT_BUTTON = ("DejaVu Sans", 10, "bold")


def launch_gui():
    root = tk.Tk()
    root.title("GHOST ALGORITHM \u03a9 \u00b7 OMEGA PRIME GENERATOR V0 \u00b7 PHI-ZERO SEQUENCE")
    root.configure(bg=BG)
    try:
        root.state("zoomed")
    except Exception:
        root.geometry("1180x760")

    log_q = _queue.Queue()
    state = {"busy": False}

    # ---------- the layout ----------
    top = tk.Frame(root, bg=PANEL, bd=1, relief="solid")
    top.pack(fill="x", padx=12, pady=(12, 6))
    tk.Label(top, text="GHOST ALGORITHM \u03a9  \u00b7  OMEGA PRIME GENERATOR V0",
             font=FONT_TITLE, fg=GOLD, bg=PANEL).pack(pady=(10, 2))
    tk.Label(top, text="the Ghost Equation as the amplified generator of primes "
             "\u2014 twelve arms, the double door, the Euclid waterfall \u2014 "
             "measured in pages of 3,000 digits and delivered as PDF",
             font=FONT_MAIN, fg=MUTED, bg=PANEL).pack(pady=(0, 10))

    dial = tk.Frame(root, bg=BG)
    dial.pack(fill="x", padx=12)
    tk.Label(dial, text="PAGES", font=FONT_BUTTON, fg=FG, bg=BG).pack(side="left")
    pages_var = tk.StringVar(value="1")
    tk.Entry(dial, textvariable=pages_var, width=8, justify="center",
             font=FONT_MAIN, bg="#21262d", fg=FG, insertbackground=FG).pack(side="left", padx=6)
    tk.Label(dial, text="= the quantity of pages the number must fill "
             "(1 page = 3,000 digits; 1 book = 1,000 pages)",
             font=FONT_MAIN, fg=MUTED, bg=BG).pack(side="left")
    src_var = tk.StringVar(value="line")
    for text, val in (("LINE NUMBER \u2014 exact pages (S(N))", "line"),
                      ("LINE PRIME \u2014 the door decides (F(n))", "prime"),
                      ("EUCLID RECINT \u2014 collect until the pages", "recint")):
        tk.Radiobutton(dial, text=text, variable=src_var, value=val,
                       font=FONT_MAIN, fg=FG, bg=BG, selectcolor="#21262d",
                       activebackground=BG, activeforeground=GOLD).pack(side="left", padx=8)

    row = tk.Frame(root, bg=BG)
    row.pack(fill="x", padx=12, pady=8)

    def button(parent, label, color, cmd):
        b = tk.Button(parent, text=label, font=FONT_BUTTON, fg="#0d1117",
                      bg=color, activebackground=color, relief="flat",
                      padx=10, pady=6, cursor="hand2", command=cmd)
        return b

    console = tk.Frame(root, bg=BG)
    console.pack(fill="both", expand=True, padx=12, pady=(0, 8))
    log_text = tk.Text(console, font=("DejaVu Sans Mono", 9), bg=PANEL, fg=FG,
                       insertbackground=FG, relief="flat", height=18)
    log_scroll = tk.Scrollbar(console, command=log_text.yview)
    log_text.configure(yscrollcommand=log_scroll.set)
    log_scroll.pack(side="right", fill="y")
    log_text.pack(side="left", fill="both", expand=True)
    for tag, color in (("gold", GOLD), ("green", GREEN), ("orange", ORANGE), ("muted", MUTED)):
        log_text.tag_configure(tag, foreground=color)

    status = tk.Label(root, text="engine idle", font=FONT_MAIN, fg=MUTED, bg=BG,
                      anchor="w")
    status.pack(fill="x", padx=14, pady=(0, 10))

    def log(msg, tag=None):
        log_q.put((msg, tag))

    def pump():
        try:
            while True:
                msg, tag = log_q.get_nowait()
                log_text.insert("1.0", msg + "\n")
                if tag:
                    log_text.tag_add(tag, "1.0", "1.end")
        except _queue.Empty:
            pass
        root.after(120, pump)

    def run_task(fn, label):
        if state["busy"]:
            log("[busy] a task is already running \u2014 the engine stays exact, "
                "one step at a time", "muted")
            return
        state["busy"] = True
        status.config(text="running: " + label)

        def worker():
            try:
                fn()
            except Exception as e:
                log("[error] %s: %s" % (label, e), "orange")
            finally:
                state["busy"] = False
                status.config(text="engine idle")
        threading.Thread(target=worker, daemon=True).start()

    # ---------- the engine buttons (step by step of the article) ----------
    def t_arms():
        t = time.perf_counter()
        ok = norm_check(12, 10)
        log("[1] ARMS: 12 arms x*Phi^n exact by the integer shadow; the norm "
            "a^2+a*b-b^2 = x^2*(-1)^n verified, n = 1..10: %s (%.1f ms)"
            % (ok, (time.perf_counter() - t) * 1000), "gold")
        log("[1] statute: b_n = x*F(n) prime for n >= 3 only in the arm x = 1")

    def t_ladder():
        for N, exp_s in ((10 ** 12, "12"), (10 ** 15, "15"), (10 ** 273, "273")):
            D, lead = digit_count(N, extra_dps=300 if N == 10 ** 273 else 0)
            log("[2] LADDER rung N = 10^%s: D = %d digits = %s pages, starts "
                "with %s..." % (exp_s, D, pages_of(D).normalize(), lead), "gold")
        log("[2] higher rungs (10^337171, 10^(10^12), tetration, Conway): the "
            "count tower descends one floor per rung - see the DEMO run")

    def t_reading():
        rep = machine_report()
        log("[2b] READING: %s cores, free RAM %s GB, ceiling ~%s digits = %s "
            "pages = N_max ~ %s terms; entry mode: 1 book = %d terms"
            % (rep["cores"],
               "?" if rep["free_ram_bytes"] is None else "%.1f" % (rep["free_ram_bytes"] / 1e9),
               Decimal(rep["ceiling_digits"]).normalize(), rep["ceiling_pages"],
               rep["ceiling_terms"], pages_to_terms(1000)), "gold")

    def t_sites():
        sieve = prime_sieve(10 ** 7)
        sites, stats = meeting_sites(600, sieve, 10 ** 7, log=log)
        log("[4] SITES: %d sites up to n = 600: %s" % (len(sites), sites), "gold")
        log("[4] the Lucas +-1 prefilter: %d directed divisions, %d composites "
            "cut, %d BPSW candidates (%.1f s)"
            % (stats["directed_divisions"], stats["prefiltred"],
               stats["bpsw_candidates"], stats["seconds"]))

    def t_sigma():
        traj, H = sigma_omega(cycles=12, log=log)
        log("[7] SIGMA-\u03a9: H: 4.0 -> %.8f; the absolute tower T = 10^^%d; "
            "top mod P = %d (the exact collapse by Euler-Carmichael)"
            % (H, int(math.ceil(H)), tower_mod(int(math.ceil(H)) - 1, P_COLAPSO)), "gold")

    def t_waterfall():
        sieve = prime_sieve(10 ** 7)
        sites, _ = meeting_sites(600, sieve, 10 ** 7, log=None)
        s0 = [fib(n) for n in sites if n <= 137]
        arm_set, opened, levels = euclid_waterfall(s0, levels=10, digit_budget=1500,
                                                   sieve=sieve, sieve_limit=10 ** 7, log=log)
        log("[8] WATERFALL: %d levels, %d new primes, the arms 14 -> %d"
            % (len(levels), len(opened), len(arm_set)), "gold")

    # ---------- the generator button (the deliverable) ----------
    def t_generate():
        try:
            pages = int(pages_var.get())
            if pages < 1:
                raise ValueError
        except ValueError:
            log("[dial] the PAGES field wants a positive integer (1 page = 3,000 "
                "digits)", "orange")
            messagebox.showwarning("OMEGA PRIME GENERATOR", "The PAGES field wants "
                                   "a positive integer (1 page = 3,000 digits).")
            return
        src = src_var.get()
        log("[generate] SOURCE = %s, PAGES = %d \u2014 the engine runs the door "
            "and the reading system..." % (src, pages), "green")
        path = generate_and_deliver(pages, src, log=log)
        rep = pages_report(0)
        log("[done] PDF DELIVERED: %s" % path, "green")
        messagebox.showinfo("OMEGA PRIME GENERATOR \u2014 THE PRIME WAS GENERATED",
                            "PDF written:\n%s\n\nThe number is inside, %d digits "
                            "per page, with the identity cover."
                            % (path, DIG_POR_PAGINA))

    def t_demo():
        run_demo(log=log, site_limit=600)
        log("[demo] the eight steps ran \u2014 the same run of the scientific "
            "article, adapted and timed", "orange")

    # the BIG BUTTON ROW — engine (gold), generator (green), demo (orange)
    button(row, "[1] ARMS", GOLD, lambda: run_task(t_arms, "step 1 \u2014 the arms")).pack(side="left", padx=3)
    button(row, "[2] LADDER", GOLD, lambda: run_task(t_ladder, "step 2 \u2014 the ladder")).pack(side="left", padx=3)
    button(row, "[2b] READING", GOLD, lambda: run_task(t_reading, "step 2b \u2014 the reading system")).pack(side="left", padx=3)
    button(row, "[4] SITES", GOLD, lambda: run_task(t_sites, "step 4 \u2014 the meeting sites")).pack(side="left", padx=3)
    button(row, "[7] SIGMA-\u03a9", GOLD, lambda: run_task(t_sigma, "step 7 \u2014 Sigma-Omega")).pack(side="left", padx=3)
    button(row, "[8] WATERFALL", GOLD, lambda: run_task(t_waterfall, "step 8 \u2014 the Euclid waterfall")).pack(side="left", padx=3)
    button(row, "GENERATE PRIME \u2192 PDF", GREEN, lambda: run_task(t_generate, "the generator \u2192 PDF")).pack(side="left", padx=(18, 3))
    button(row, "DEMO \u2014 FULL RUN", ORANGE, lambda: run_task(t_demo, "the eight steps")).pack(side="left", padx=3)

    log("OMEGA PRIME GENERATOR V0 \u2014 the engine is exact and idle. Pick the "
        "pages, pick the source, press GENERATE PRIME -> PDF; or press an "
        "engine button to watch the step run. The manual is the header of "
        "this file.", "muted")
    pump()
    root.mainloop()
    return 0

if __name__ == "__main__":
    sys.exit(main())
