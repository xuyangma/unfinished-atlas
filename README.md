![Unfinished Atlas](assets/mark.svg)

# Unfinished Atlas

**The Pursuit of Understanding.**  
An evidence-grounded scientific reasoning framework for AI agents.  
*Question deeply. Conjecture boldly. Verify rigorously.*

[中文](README_CN.md) · [Examples](examples/inquiries.md) · [Contribution map](docs/contributions.md)

A research map is always provisional. Mark what the evidence establishes, where competing explanations still fit, and which observation could redraw the boundary. An agent can propose an explanation long before the evidence distinguishes it from its rivals. Unfinished Atlas makes that gap explicit and asks which observation would change the decision. Its protocols apply across mathematics, statistics, computing, engineering, the natural and social sciences, and interdisciplinary research.

## Install in a Codex project

From this repository, run the following with Python 3 and an existing target project directory. Open the target project in a fresh Codex session and select the skill by name.

```sh
python3 install.py /path/to/your/project
```

The installer copies the self-contained skill into the project's `.agents/skills/unfinished-atlas` and stops if that name is occupied. To uninstall, remove only that directory after checking for your own edits. Install this edition from its repository.

## Start with a decision

> $unfinished-atlas Two river stations show opposite nutrient trends. One changed its sampling schedule. Which observation would distinguish a timing artifact from a real change?

The entry selects an operation, inspects the evidence and returns a decision with its revision condition.

| Route | What the agent produces |
| --- | --- |
| A · Ideate | An independent proposal first, then a critique and two rounds of novelty search |
| B · Diagnose | Competing explanations, predictions in opposite directions and a discriminating test |
| C · Review | An audit of controls, budgets, replication units and the strongest defensible claim |
| D · Distill | Versioned method cards with source locators, scope, counterexamples and admission decisions |
| E · Execute | Work against an agreed protocol, a prospective forecast and a record of what changed |

[Read the entry](skills/unfinished-atlas/SKILL.md) for routing and the [admission protocol](skills/unfinished-atlas/references/admission.md) for evidence standards. The integration adds a recorded independent idea before strategy use, explicit dependence checks, traceable novelty searches and decision calibration. Strategy selection and critique rely on the host following the instructions.

## Public evidence and limits

The [public register](skills/unfinished-atlas/references/strategies.md) contains two bibliographic leads and zero admitted scholar strategies. With missing evidence, use general methods and report the gap. A study's team, an inferred pattern and a proposed transfer receive separate labels. The [examples](examples/inquiries.md) are synthetic. Effects on research decisions remain unevaluated. Codex is the target host. Other platforms are untested.

## Privacy, licensing and participation

Unfinished Atlas has no telemetry client, background service or automatic sync. Searches and file access depend on the host, its permissions and the research request. Check platform data policies before supplying confidential material. [Security](SECURITY.md)

Original material is source available under [PolyForm Noncommercial 1.0.0](LICENSE). Uses beyond the license permissions require [separate authorization](COMMERCIAL_LICENSING.md). The original third-party grants apply to their respective components.

Credit goes to Research Taste Distillation, Nuwa, Orchestra AI Research Skills and K-Dense Scientific Agent Skills. Additional methodological influences and original notices are recorded in [third-party notices](THIRD_PARTY_NOTICES.md). Cite the release and revision using [CITATION.cff](CITATION.cff). For changes see [contributing](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and [roadmap](ROADMAP.md).
