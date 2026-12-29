# Boissière 1556 rules — working transcription

**Profile:** `boissiere-1556-joyner-2025`  
**Status:** setup and regular movement transcribed; capture and victory audit ongoing.

## Source hierarchy

1. Claude de Boissière, *Le très excellent et ancien jeu Pythagorique, dict Rythmomachie* (1556).
2. J. F. C. Richards, “Boissière's Pythagorean Game,” *Scripta Mathematica* 12 (1946), 177–217.
3. David Joyner, *The Recreational Arithmetic of Rithmomachia* (2025-06-08), which explicitly narrows its discussion to Boissière's 1556 rules and includes two worked games.

Joyner is the operational transcription; disagreements must be logged rather than blended with other variants.

## Confirmed setup and movement

- Board: 8 files × 16 ranks; `(file, rank)` zero-based; rank 0 is White's home edge.
- White/Even moves first.
- Turn structure: initial captures, exactly one regular move to an empty square, final captures.
- No piece jumps over another.
- Circle: exactly one square orthogonally.
- Triangle: exactly two squares orthogonally; intermediate square must be empty.
- Square: exactly three squares orthogonally; both intermediate squares must be empty.
- No diagonal movement/capture in this version.
- Pyramid moves as a square (three orthogonal squares). Active components remain available for capture.
- White pyramid: 91 = 36+25+16+9+4+1.
- Black pyramid: 190 = 64+49+36+25+16.
- No draws in this transcription; a player with no legal regular move loses.
- Joyner explicitly excludes the no-repetition rule from this Boissière version.

## Initial army checksums

- White: 24 board pieces; material total 1312.
- Black: 24 board pieces; material total 1752.
- White begins on ranks 0–3; Black on ranks 12–15.

## Capture methods requiring implementation

1. Numbering: a friendly piece can reach an enemy-occupied square under regular movement geometry and has equal value.
2. Addition: two friendly pieces can each reach the target square; their values sum to the target value.
3. Subtraction: two friendly pieces can each reach the target square; their absolute difference equals the target value.
4. Multiplication: clear orthogonal line; target value equals attacker value times the number of vacant intervening squares (special multiplier 1 coincides with numbering).
5. Division: inverse multiplication; exact direction/edge cases must follow §4.5.5.
6. Siege: enemy piece has no legal regular move due to surrounding/blocking pieces and/or board edge.
7. Pyramid: total value or active component value can participate; component capture reduces pyramid value, total capture removes the pyramid.

The exact timing, optional/compulsory nature, multi-capture selection, sequential resolution, and chain-capture semantics must be tested against Joyner §§4.5 and 5 before freezing the profile.

## Victory conditions

- No legal move: loss.
- Common victories: body, goods, law-suit, honor, and related conventions with agreed thresholds (examples include 4 pieces and value 100).
- Proper victories: small (3 pieces), big (4 pieces with two distinct coordinating progressions among triples), great (4 pieces containing arithmetic, geometric, and harmonic progressions among triples).
- Joyner's Boissière transcription does not require proper-victory triples to be collinear or form a geometric board pattern.
- Thresholds must be explicit game configuration, not hidden constants.

## Open audit items

- Ownership and exact timing of initial captures.
- Compulsory vs optional capture choices.
- Simultaneous vs sequential capture resolution and chains.
- Multiplication/division blockers and distance edge cases.
- Exact common-victory conventions and pyramid handling in captured-piece counts.
- Proper-victory territory boundary and pyramid formation semantics.
