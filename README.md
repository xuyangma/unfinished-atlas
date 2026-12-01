![Unfinished Atlas](assets/mark.svg)

# Unfinished Atlas

**The Pursuit of Understanding.**  
A framework for distilling how scientists make discoveries into research strategies that AI agents can study, test, and adapt across disciplines.
*Question deeply. Conjecture boldly. Verify rigorously.*

Science passes down ways of discovering as well as discoveries. Two researchers can see the same unexpected result and choose different experiments. One suspects the instrument and repeats the measurement by another means. The other sees a limit of the theory and looks for a case where its prediction must fail. What did each notice? What evidence would change either researcher's mind?

**Unfinished Atlas calls the work of recovering those choices from the public record research strategy distillation.** Papers, books, lectures, and documented experiments can show why a team chose one question, which assumption it challenged, how it devised a method, and why a particular comparison mattered. A strategy card turns that evidence into a usable decision: when to try the method, what to do, what it predicts, and when to abandon it. Each card cites the source and distinguishes the authors’ stated reasoning from an inference drawn across works.

The aim is a library in which methods can travel across fields without losing their limits. A statistician’s check for dependence, for example, could help an ecologist ask whether a hundred observations represent a hundred independent sites. That analogy suggests an experiment; its value in the new setting remains to be tested. An agent can use the same discipline when proposing an algorithm, diagnosing a failure, or choosing between competing hypotheses.

The public alpha provides the distillation protocol and two bibliographic starting points. No scholar-derived strategy has yet been admitted to the public register. **The long-term goal is for AI to learn how people create knowledge, and to put those methods to work on questions that remain open.**

[Examples](examples/inquiries.md) · [Contribution map](docs/contributions.md) · [Chinese edition](README_CN.md)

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
| E · Execute | Work against an agreed protocol with execution safeguards, a prospective forecast and a record of what changed |

[Read the entry](skills/unfinished-atlas/SKILL.md) for routing, the [admission protocol](skills/unfinished-atlas/references/admission.md) for evidence standards, and the [execution safeguards](skills/unfinished-atlas/references/execution.md) for compute and evaluation controls. The integration adds a recorded independent idea before strategy use, upfront admitted-ID anchoring, explicit dependence and post-processing isolation checks, traceable novelty searches and decision calibration. Strategy selection and critique rely on the host following the instructions.

## Public evidence and limits

The [public register](skills/unfinished-atlas/references/strategies.md) contains two bibliographic leads and zero admitted scholar strategies. With missing evidence, use general methods and report the gap. A study's team, an inferred pattern and a proposed transfer receive separate labels. The [examples](examples/inquiries.md) are synthetic. Effects on research decisions remain unevaluated. Codex is the target host. Other platforms are untested.

## Privacy, licensing and participation

Unfinished Atlas has no telemetry client, background service or automatic sync. Searches and file access depend on the host, its permissions and the research request. Check platform data policies before supplying confidential material. [Security](SECURITY.md)

Original material is source available under [PolyForm Noncommercial 1.0.0](LICENSE), plus an explicit [internal research-use permission](COMMERCIAL_LICENSING.md#additional-permission-for-internal-research-use) that allows internal use by commercial research teams and company labs. Direct commercial monetization—such as paid skill listings, paid SaaS/APIs, paid courses, or consulting deliverables—still requires [separate authorization](COMMERCIAL_LICENSING.md#uses-requiring-separate-authorization). The original third-party grants apply to their respective components.

Credit goes to Research Taste Distillation, Nuwa, Orchestra AI Research Skills and K-Dense Scientific Agent Skills. Additional methodological influences and original notices are recorded in [third-party notices](THIRD_PARTY_NOTICES.md). Cite the release and revision using [CITATION.cff](CITATION.cff). For changes see [contributing](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and [roadmap](ROADMAP.md).
