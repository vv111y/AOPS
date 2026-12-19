# Designing work for people and agents

**Where should a person, a model or a program make the decision?** Consider a system that reads project events, investigates failures and recommends repairs. It may be reasonable for software to collect every permitted event, for a model to compare explanations, for a lead to choose a repair and for a separate program to enforce its scope. Asking how autonomous the entire system should be hides those choices.

## Four results worth transferring carefully

| Source | What the source contributes | How to test the idea in agent operations |
| --- | --- | --- |
| [Galbraith, Organization Design, 1974](https://pubsonline.informs.org/doi/10.1287/inte.4.3.28) | A theory connecting task uncertainty, information processing and organizational form. It predates language models. | Count the clarification and reconciliation work a split creates. If most messages cross a proposed boundary, compare one owner with a more explicit interface. |
| [Bainbridge, Ironies of Automation, 1983](https://www.sciencedirect.com/science/article/pii/0005109883900468) | Industrial automation can leave operators responsible for unusually difficult exceptions. The paper supplies a human-factors argument, not a rate for agent failures. | Give an uninvolved operator only the recovery packet after a simulated interruption. Measure time to reconstruct the state and detect the unsafe next action. |
| [Parasuraman, Sheridan and Wickens, 2000](https://pubmed.ncbi.nlm.nih.gov/11760769/) | Information acquisition, analysis, decision selection and execution can have different automation levels. | Vary who selects an action while keeping execution controls fixed. Count avoided errors and legitimate work blocked. |
| [Vaccaro, Almaatouq and Malone, 2024](https://www.nature.com/articles/s41562-024-02024-1) | A meta-analysis of more than 100 experiments found that human–AI combinations on average underperformed the stronger standalone participant. Creation and decision tasks differed. The studies span varied systems and largely predate current agent harnesses. | Compare the joint workflow with the stronger feasible baseline. Isolate work that requires human judgment or authority from work where another approval supplies little information. |

## Design the escalation before the hierarchy

Imagine a daily collection job lost access to one source. An analyst can still verify a claim from a second primary record. A delivery job, meanwhile, has an unknown acknowledgement. A single red or green status for the whole system would either discard valid work or obscure an uncertain side effect.

| Stage | Default for this example | Escalate when |
| --- | --- | --- |
| Observe | A collector records timestamps, provenance, missing intervals and duplicates | A required input is absent or has silently changed meaning |
| Investigate | An analyst tests competing explanations on permitted data | Independent observations conflict in a way that changes a conclusion |
| Decide | A supervisor applies the request's evidence standard to each claim | The outcome depends on an unresolved preference, new risk or changed mandate |
| Execute | A bounded writer checks exact content, destination and current permission | The requested effect exceeds authority or an earlier effect remains unknown |
| Learn | A reviewer links the actual outcome to the decision and suggests a counterexample | A proposed rule would change future permissions or harm a previously passing case |

A good escalation names the decision needed, its consequence, the evidence already checked, the cheapest safe alternative and what can continue. An operator should be able to reject the recommendation without reconstructing the entire conversation.

## What repeated supervision can miss

In the [Andon café account](../evidence/operations.md#p117), local feedback coexisted with recurring operating problems. In the [Factory account](../evidence/planning.md#p120), repeated adversarial review expanded the feature list. Both are anecdotes. Together they suggest a discriminating experiment. Hold total supervision time constant, compare frequent patch review with a periodic review of the goal, and measure whether accepted work changes the downstream result.

For tightly coupled work, the cost of repeating context and reconciling incompatible edits may favor one owner. Independent questions, competing designs and separately checkable outputs can justify more workers. Use [delegation studies](coordination.md) to choose the comparison and [the planning protocol](../practice/supervision.md) to limit drift.
