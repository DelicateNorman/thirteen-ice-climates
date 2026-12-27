# Can more than thirteen stable ice climates coexist?

Take annual mean heating from the full orbital integral, linear cooling, heat diffusion on the sphere and a jump in absorbed radiation at freezing. At one fixed set of parameters, how many different strictly stable zonal temperature profiles are possible? North and south need not agree.

[25-page analysis](proof.pdf) · [text](proof.md) · [verification notes](log.md)

**Results for review.** A strictly stable profile has at most four ice margins. For sine of obliquity 4/5, ice-to-water absorptivity ratio 1/2 and dimensionless freezing threshold 3/4 we construct at least thirteen stable profiles at every positive diffusion length d ≤ 0.000001. At these same parameters there are exactly thirteen for all sufficiently small positive d. That last exclusion has no claimed numerical threshold. The question asks if the upper bound thirteen holds at arbitrary allowed parameters.

![Thirteen limiting patterns at the same parameters](climates.png)

The figure gives limiting latitudes, north up. Codes read from south to north. Water is 1, ice is 0; consecutive equal digits mean there is no crossing in the intervening candidate interval.

## Reproduction

Tested with Python 3.12.3:

```sh
python -m pip install python-flint==0.9.0
python seasons.py
python seasons.py --claim 10101
python seasons.py --claim 01010
```

The final line is an intentional rejection. [seasons.py](seasons.py) encloses the annual insolation and slope at four bracket endpoints by bounded quadrature at two precisions. It checks auxiliary constants and enumerates the allowed five-region patterns. The pattern check is conditional on the theorem and its fixed parameters; it is not a general equilibrium solver. The proof of the bounds on other latitudes and of uniform stability requires the analysis on pages 4–22.

For independent numerical checks and the illustration:

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
MPLBACKEND=Agg python profiles.py
```

[profiles.py](profiles.py) computes the limiting roots using a day-first seasonal integral. It also solves the linear temperature response by shooting from the two poles, estimates the edge locations and tests the finite stability matrices at two larger d. Those runs are numerical diagnostics, not proofs that the illustrated count holds at the larger d.

The [65 selected development records](development.jsonl) contain source checks, exploratory calculations, proof text, draft code, progress updates and verification output. They are excerpts, not a complete transcript. Run the final files for reproduction. Rebuild the PDF with Pandoc, TeX Live and [layout.tex](layout.tex):

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text, figure and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
