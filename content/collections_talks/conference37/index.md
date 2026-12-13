---
title: 'ARA: Agentic Reproducibility Assessment For Scalable Support Of Scientific Peer-Review'

# Use the admin profile for Kevin Riehl, preserving the supplied author order.
authors:
  - admin
  - Andres L. Marin
  - Nikiforos Zacharof
  - Fan Wu
  - Patrick Langer
  - Robert Jakob
  - Anastasios Kouvelas
  - Georgios Fontaras
  - Michail A. Makridis

author_notes:
  - 'Equal contribution; shared first authorship'
  - 'Equal contribution; shared first authorship'

date: '2026-12-12'
publishDate: '2026-11-05'
url_code: 'https://github.com/AndresLaverdeMarin/agentic_reproducibility_assessment'
url_dataset: 'https://github.com/AndresLaverdeMarin/agentic_reproducibility_assessment'

publication_types: ['conference-journal']
publication: "*40th Annual Conference on Neural Information Processing Systems (NeurIPS 2026), NeurIPS’26 Workshop on AI-Native Academia: Authorship, Peer Review, and Conference Governance under AI, Atlanta, USA, December 9-13, 2026.*"

abstract: "*40th Annual Conference on Neural Information Processing Systems (NeurIPS 2026), NeurIPS’26 Workshop on AI-Native Academia: Authorship, Peer Review, and Conference Governance under AI, Atlanta, USA, December 9-13, 2026.*"

tags:
- reproducibility
- scientific peer review
- LLM agents
- AI-native academia
- eth
- conference
- workshop

featured: true

image:
  focal_point: ''
  preview_only: false

---

*40th Annual Conference on Neural Information Processing Systems (NeurIPS 2026), NeurIPS’26 Workshop on AI-Native Academia: Authorship, Peer Review, and Conference Governance under AI, Atlanta, USA, December 9-13, 2026.*

Scientific peer review increasingly struggles to assess reproducibility at the scale and complexity of modern research output. Evaluating reproducibility requires reconstructing experimental dependencies, methodological choices, data flows, and result-generating procedures, which often exceeds what human reviewers can provide given the growing number of submissions and time constraints. Agentic Reproducibility Assessment (ARA) formalizes reproducibility assessment as a structured reasoning task over scientific documents. Given a paper, ARA extracts a directed workflow graph linking sources, methods, experiments, and outputs, then evaluates its reconstructability using structural and content-based scores for reproducibility assessments. Experiments on 213 ReScience C articles -- the largest cross-domain benchmark of human-validated computational reproducibility studies considered to date -- demonstrate ARA's generalizability and consistent workflow reconstruction and assessment across LLMs, model temperatures, and scientific domains. These results highlight ARA's potential to complement human review at scale and support next-generation peer review. ARA consistently achieves 61% accuracy on three reproducibility assessment benchmarks, highlighting its potential to complement human review at scale and enabling next-generation peer review.

Kevin Riehl and Andres L. Marin contributed equally to this work and share first authorship.

[Code and data on GitHub](https://github.com/AndresLaverdeMarin/agentic_reproducibility_assessment).

<table>
  <tr>
    <td>{{< figure src="neurips_1.jpg" width=100 >}}</td>
    <td>{{< figure src="neurips_2.jpg" width=100 >}}</td>
    <td>{{< figure src="neurips_3.jpg" width=100 >}}</td>
    <td>{{< figure src="neurips_4.jpg" width=100 >}}</td>
  </tr>
  <tr>
    <td>{{< figure src="neurips_5.jpg" width=100 >}}</td>
    <td>{{< figure src="neurips_6.jpg" width=100 >}}</td>
  </tr>
</table>
