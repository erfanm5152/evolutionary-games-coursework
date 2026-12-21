# Evolutionary Controllers — Coursework Results

Computational Intelligence coursework on comparing three evolutionary controller experiments. This results archive includes the recorded numeric outputs from the student's runs, plots produced from those observations, and a dependency-free summary script.

## Reproduce the summary

~~~sh
python summarize.py
~~~

The script reads the saved observations and validates each best, mean and worst value against the corresponding per-agent row. There is one row per logged selection step.

| CSV | Columns |
| --- | --- |
| fitness scenario | Best, mean and worst fitness |
| fitness scenario with the _all suffix | Individual fitness observations for that step |

The per-agent rows describe candidate pools before survivor sampling. Selection pools may combine candidates from two generations. Compare progress within each run because the scenarios use different physics and run lengths.

![Best, mean and worst fitness across the three recorded runs](docs/recorded-fitness.png)

| Scenario | Logged selection steps | Peak fitness | Initial mean | Final mean |
| --- | ---: | ---: | ---: | ---: |
| Helicopter | 9 | 32,744 | 635.15 | 1,280.24 |
| Gravity | 21 | 48,520 | 635.41 | 2,038.32 |
| Thrust | 20 | 2,224 | 1,033.81 | 1,665.60 |

![Empirical percentiles of fitness in the initial and final selection pools](docs/fitness-percentiles.png)

## Framework credit

The original experiments ran against the [EvolutionaryGames framework](https://github.com/HosseinZaredar/EvolutionaryGames). This archive contains measured results and their analysis. The upstream game implementation, artwork and executable checkpoints are separate from this publication, so the included script analyzes saved runs.
