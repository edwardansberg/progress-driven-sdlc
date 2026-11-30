# Optional Features

Everything here is off unless the human explicitly asks for it. Routine work reads none of these files, updates none of them and does not offer them. Using a feature changes no authority: decisions still go into the [work record](../progress-agent.md).

## Features

- [Project Blueprint](project-blueprint.md) with its [renderer template](project-blueprint-template.html): one persistent HTML page that explains the roadmap, the main components and the important flows. Create or refresh it only on an explicit request. It is a derived view and never an authority.
- [Execution and review loop](autonomous-review-loop.md): a specification for bounded exchanges between an executing agent and a reviewing assistant. No controller is included. It stays Off without the complete bounded human grant that the contract defines, and it is written for one specific pair of tools.
- Visual explanations: the rules below.

## Visual explanations

Text is the default. Create a visual when the human asks for one. At a rare milestone you may offer one for a clear comprehension need; wait for agreement and do not repeat an offer that was declined or left unanswered. Video is out of scope.

- Use the simplest useful format, readable labels, sufficient contrast, keyboard access and a text alternative.
- Name the source revision and separate facts from proposals.
- Default to one self-contained offline HTML file. Inspect scripts before you preview them and escape untrusted text.
- Include no secrets, unapproved dependencies, network calls, tracking, persistent writes, hosting, installation or extra spending.
- Keep disposable explainers outside tracked product content unless the human approves. Disposable does not mean you may delete retained evidence.
- Record any decision that results in its authoritative home.
