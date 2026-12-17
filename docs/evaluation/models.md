# Comparing engineering models

[Catalog](../../readme.md#engineering-models) · [PE-01 drawing exercise](plate.md) · [Sources and audit](../audits/2026-12-17.md)

**December 17, 2026** · The numbers below come from published evaluations. This repository did not run the models.

## Designing an assembly from a brief

[AdamBench](https://adam.new/research/adambench) gives agents a mechanical brief and a CAD environment. Two model judges score the resulting assembly against a rubric. The authors publish examples and aggregate results while keeping individual briefs and source models private.

| Model | Medium | High | Max | Mean inference cost at Max per CAD generation |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | 83.9 | 87.9 | 91.5 | $12.18 |
| GPT-6.2 Astra | 85.5 | 88.1 | 89.2 | $10.56 |
| Claude Fable 5.2 | 85.1 | 87.5 | 88.5 | $36.68 |
| GPT-6.2 Sol | 81.3 | 83.5 | 87.5 | $1.65 |
| Claude Opus 5.5 | 78.2 | 80.3 | 85.4 | $15.63 |

Source — [Adam Research, December 15](https://adam.new/research/adambench/astra-6-3). Scores are mean inspection points out of 100. Costs are specific to these runs. Effort names do not establish equivalent compute budgets across providers.

**Decision example.** For GPT-6.3 Astra, the move from High to Max added 3.6 mean points and raised reported inference cost from $3.10 to $12.18 per generation. If iteration cost matters, run a representative assembly at both settings and count how many designs pass your own checks without manual repair.

**What a reviewer can catch.** In Adam’s robot-arm example, the mounting holes lined up but the side plates blocked screw insertion. Inspect the assembly sequence, fastener access, interference through travel and the ability to remove service parts.

## Reconstructing existing hardware

[BenchCAD 2.1 Core](https://benchcad.com/) uses 100 cases across six tasks, including parts, assemblies and circuit connectivity. [Kaggle](https://www.kaggle.com/benchmarks/benchcad-org/benchcad-2-1-core) runs coding agents under a common budget and averages three runs per case, according to [BenchCAD’s launch notes](https://benchcad.com/news.html).

| Model | Agent | Effort | Core score |
| --- | --- | --- | ---: |
| GPT-6.3 Astra | Codex 0.165.0 | Max | 86.7% |
| GPT-6.2 Astra | Codex 0.165.0 | Max | 86.2% |
| Claude Fable 5.2 | Claude Code 2.1.322 | Max | 74.1% |
| Gemini 4 Neon | Antigravity CLI 1.5.16 | Xhigh | 70.0% |
| Gemini 4 Carbon | Antigravity CLI 1.5.3 | High | 64.5% |

Selected results from the [December 15 leaderboard mirror](https://benchlm.ai/benchmarks/benchcad). The live Kaggle table could not be read directly during this review. The [December 8 announcement](https://benchcad.com/news.html) predates GPT-6.3 Astra. Compare agents as configured and avoid interpreting small gaps as statistically established differences.

**Why the same model can have two scores.** [Anthropic reports 83.5%](https://www.anthropic.com/research/claude-electronics-design) for Fable 5.2 with its own tools. Kaggle’s 74.1% used another setup. Keep the agent, tools, retry policy and budget with the score. An AdamBench inspection point and a BenchCAD percentage measure different tasks.

## Evidence from engineering teams

| Study | What the team did | What still needs checking |
| --- | --- | --- |
| [OpenAI and Mazda](https://openai.com/index/mazda-openai-automotive-design-astra/) | Agents explored front-panel shapes in OpenFOAM. Mazda retested the whole car in STAR-CCM+ and found a drag penalty | Define the system objective before optimizing a proxy. The study names Astra without establishing a 6.3-specific result |
| [Anthropic and Diode](https://www.anthropic.com/research/claude-electronics-design) | Fable 5.2 designed three prototypes. Engineers fabricated and tested the devices | Electrical validation, thermal testing and certification remained open |
| [DeepMind, Apptronik and Mercedes-Benz](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) | Robotics ER tracked the sequence and Robotics 2.5 controlled the hands and arms while sorting brackets | Re-evaluate on the target robot, fixtures, lighting and part mix. Count interventions and partial completions |

## Comparing runs on your own files

Keep a copy of the input revision and the original output from each attempt. Record human interventions even if the final artifact passes.

| Task | Baseline to save | Independent check |
| --- | --- | --- |
| CAD edit | Feature tree, datums, interfaces | Rebuild at a second parameter value and reimport the neutral file |
| Simulation | Mesh, units, boundary conditions, reference quantity | Check convergence, conservation and sensitivity to mesh changes |
| PCB revision | Netlist, fixed elements, original rule violations | Compare connectivity and rerun electrical and design-rule checks |
| Inspection | Labeled recordings and synchronized sensor data | Count missed events, false alarms and timestamp errors |
| Robot task | Hardware or simulator version, scene, reset policy | Report successful trials, recoveries and interventions separately |

For a small shared input, start with [PE-01](plate.md). For more studies, see the [MIT CSAIL survey](https://mit-cdfg.github.io/Survey-AI-for-3D-modeling-Robotics/).
