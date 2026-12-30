# The Collective Theory of Change of AI Safety

Jason Fantl, Averroes Labs · 23 December 2026

[PDF](https://averroeslabs.org/blog/ai-safety-theories-of-change.pdf) · [Web page](https://averroeslabs.org/blog/ai-safety-theories-of-change/) · [Data and code](https://github.com/AverroesLabs/ai-safety-toc-map)

**Summary.** Almost everyone in AI safety has a theory of change (ToC), a flowchart mapping how their work will reduce catastrophic risk from AI, or in some way make AI go well. The collection of these ToCs can be merged into a single map of how to make AI go well, which we hope can help researchers (human or agent) navigate what to work on. We collected 56,768 documents (web pages, blog posts and papers) from the AI safety community, extracted 85,901 passages describing ToCs from them, and then merged these into one giant map of about 230,000 nodes. We did this by merging similar steps and filling in missing ones, each marked as such so you can track where each step comes from and how many sources contribute to each step. Our map has many limitations, so view it as a very rough snapshot of the AI safety community and its thoughts on making AI go well.

Explore our [interactive site](https://averroeslabs.org/ai-safety-toc-map/) where you can click through the 230k nodes, see what they connect to, and get links to their sources. We also have prompts you can use with your agent to create your own ToCs or explore the ToCs of AI safety. All the code and data needed to recreate our results is available at our [repository](https://github.com/AverroesLabs/ai-safety-toc-map).

![The whole map, with "AI goes well" at the center and branches growing outwards to concrete work](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-map.png)

**Figure 1.** The collective theory of change of AI safety. Every AI safety ToC is combined into one graph, which is visualized here as a force-directed graph. The leaf nodes are the first steps of ToCs, which then feed into intermediate steps of the ToCs, continuing until every ToC reaches the ultimate goal of AI safety: Making AI go well. [Full-size poster (PDF)](https://github.com/AverroesLabs/ai-safety-toc-map/releases/download/v1.0/poster-day.pdf).

## Introduction

We are in a moment of existential proportions, where the actions we take today will determine whether humanity flourishes or perishes. To that end, the AI safety community is working towards one goal: making AI go well. How exactly we do this is unclear, and as such, there are a number of proposals being discussed. We hope that by collecting all these proposals in one place we can synthesize a high-level view of what the community is thinking, inform researchers (human or agent) on how their work could help, and help researchers choose their next project.

We collected proposals that give a map of the steps leading to AI going well. These maps are typically called **theories of change** (ToCs), and that is what we will call them for the rest of this post. Figure 2 is an example of a ToC, where we see how each step leads to the next, eventually reaching the goal we are working towards.

![A theory of change as a small tree: requiring developers to plan fixes and authorities following up lead to developers fixing incident failures, which together with sharing incident lessons leads to AI safety improving across the industry](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-example.png)

**Figure 2.** A ToC from GovAI's [Improving Frontier AI Incident Reporting Regimes](https://www.governance.ai/research-paper/improving-frontier-ai-incident-reporting-regimes), as our LLM extracted it. Each box is a step, and each arrow means "leads to", from the work at the bottom to the goal at the top.

Our goal was to collect as many of these as possible for AI safety, and to combine them into one map that represents the collective theory of change of AI safety.

This post focuses on building one map for AI safety, but there are many related projects you may find more useful:
* The [AI Safety Theory of Change Tracker](https://github.com/satori-co/toc-tracker), which keeps live updates on the individual ToCs of 49 AI safety organizations and researchers.
* The [Shallow Review of Technical AI Safety, 2026](https://2026.shallowreview.ai/), which provides an overview of each research area.
* The [aisafety.com map](https://aisafety.com/map), which lists key organizations, programs, and other resources in the AI safety space.
* The [International AI Safety Report](https://internationalaisafetyreport.org/), which has curated opinions on risks and mitigations of AI. This is a common source for policymakers.
* The [80,000 Hours problem profiles](https://80000hours.org/problem-profiles/), which list some of the most pressing world problems, especially those posed by AI. We took heavy inspiration from 80,000 Hours' list of problems when creating our map.

We chose the ultimate goal of our map to be "AI goes well", but what it means for AI to go well varies widely. We attempt to include all of these interpretations in the data, save for a few. We found that the extracted ToCs fell into three main aims: reducing existential risk (X-risk), reducing the risk of astronomical suffering (S-risk), and using AI to bring about the flourishing of humanity. We ignored ToCs that assume humanity is wiped out or eternally suffering as an intermediate step, and ToCs that are about AI but not about AI going well, such as consumer protection.

## Method

### Data collection

We scraped webpages from LessWrong, arXiv, blogs, podcasts, grant pages, project pages like SPAR, and others. We selected these sources by using existing AI safety resource maps ([aisafety.com map](https://www.aisafety.com/map) and [shallow reviews of technical AI safety](https://www.lesswrong.com/posts/Wti4Wr7Cf5ma3FGWa/shallow-review-of-technical-ai-safety-2025-2)), and by asking AI safety researchers for data sources they knew of. This produced 56,768 documents from 375 websites.

**Table 1.** The sources of our data. A small LLM (gpt-6-luna) screened each document for arguments on making AI go well, and if it contained at least one, a larger LLM (gpt-6.2-sol) read the document in full and extracted passages describing ToCs.

| Source | How we collected it | Documents | Read in full | Passages |
|:----------------|:----------------------------------------------|-------:|-------:|-------:|
| LessWrong and Alignment Forum | Every post with one of 113 AI tags, or on the Alignment Forum, 2007–2026, through the site's API | 18,598 | 18,432 | 35,656 |
| EA Forum | Every post with one of 88 AI tags, 2013–2026, through the site's API | 8,111 | 8,073 | 13,032 |
| Organization sites | Up to 120 pages from each organization on the aisafety.com map and each site found in the hand collection, from the site's sitemap (333 sites) | 13,822 | 7,843 | 17,843 |
| Blogs and podcasts | Up to 600 pages from each of 49 researchers' blogs, single-plan sites (such as AI 2027), podcast sites (such as 80,000 Hours and AXRP) and funders' sites | 5,634 | 2,503 | 7,378 |
| arXiv | Papers matching 29 safety and governance searches: abstract, introduction and conclusion | 7,921 | 4,556 | 8,848 |
| Manifund | Every project, through the site's API | 2,146 | 1,201 | 1,572 |
| Hand collection | Agents searched for stated ToCs: shallow reviews, SPAR and AI Safety Camp projects, funders' pages, podcasts and others | 536 | 536 | 1,572 |
| Total | | 56,768 | 43,144 | 85,901 |

From the documents, we then used an LLM to identify and extract any passages that state how some work would lead to AI going well (this prompt and others are in [our repository](https://github.com/AverroesLabs/ai-safety-toc-map/tree/main/prompts)). The ultimate goal of a passage was not always explicit, as, for example, in the motivation section of a paper, or in a comment on a blog post connecting two ideas. We included all of these passages and later filtered out any that were not relevant. In total, we extracted 85,901 passages.

An LLM (gpt-6.1-terra, which also did the placement below) then converted each passage to a directed graph, where each box was a step, such as an action or a result, and each link indicated that one step would lead to the next. For example, "Running ads for AI safety" leads to "The public is more aware of AI safety". After dropping 9,283 passages that were not about AI going well or were not ToCs (see below), we produced 76,618 extracted ToCs with a total of 387,672 steps. Figure 3 shows three examples of extracted ToCs, to provide the reader with an idea of what this data looked like.

![Three extracted theories of change side by side: auditors finding AI research sabotage, know-your-customer checks for cloud compute, and a fund bringing new researchers into AI safety](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-samples.png)

**Figure 3.** Three example extracted ToCs. A is from [keshavs on LessWrong](https://www.lesswrong.com/posts/qKYx5NRsMcyadY8Bk/concrete-directions-for-preventing-ais-from-sabotaging), B is from [Egan and Heim (2023)](https://arxiv.org/abs/2310.13625) and C is from the [AI Risk Mitigation Fund](https://www.airiskfund.com/). Each box is a step, and each arrow means "leads to".

### Processing

The goal is to combine all of these extracted ToCs into one map. This turned out to be more of an art than a science. Below we describe the methods we tried and the method we eventually landed on, but we encourage others to build on this.

The simplest approach to merging extracted ToCs is to combine steps with identical text. This fails for several reasons: slight variations in phrasing won't merge, extracted ToCs often skip steps, and they often do not state their final goal.

As an initial attempt to process the data, we let an LLM decide which steps to merge. This produced many small unconnected pieces and created one large piece with thousands of steps directly under "Reduce X-risk". This was because authors failed to list AI going well as the final step, leaving their ToCs disconnected, and they skipped steps, causing most steps to sit directly under "Reduce X-risk". To reduce the issue of missing steps, we let the LLM replace the link between a step and its parent in an extracted ToC if it could find a more specific node in the map connecting the step to the parent, as long as the new parent sat underneath the original parent. This allowed ToCs to fill in missing steps by using steps from other ToCs, which reduced the number of children directly underneath "Reduce X-risk". This method unfortunately caused the structure of the map to depend on the order in which extracted ToCs were added, causing the resulting map to be highly stochastic. We fixed this by scoring every step by how confident an LLM was in placing it under an existing node in the map, then adding the steps from strongest to weakest. While this reduced the stochasticity and also improved the placing step (a step that was previously low-confidence might be high-confidence once enough nodes are added to the map), there were sometimes still up to a hundred nodes under a single parent. To fix this, we allowed an LLM to sort a parent's children into new nodes, which we call groups, when the parent had more than 10 children. Groups are not part of any author's ToC, which is relevant for later analysis. This made the map more manageable. The final issue we noticed was that the top few layers of the map were arbitrary and still fairly stochastic.

We found that LLMs struggled to write the general upper layers of the map on their own, which matches others' findings that LLMs place the general, inner nodes of a taxonomy much less accurately than its leaves ([Wullschleger et al., 2025](https://arxiv.org/abs/2505.19838)). We therefore followed prior work that anchors LLM-extracted claims to a human-made set of categories ([Garg and Fetzer, 2025](https://arxiv.org/abs/2501.06873); [Powell and Caldas Cabral, 2025](https://doi.org/10.1080/13645579.2025.2591157)). No such set existed for AI safety, so we wrote the first few layers of the map by hand. These hand-written nodes were guided by the existing data that LLMs had already attempted to organize, and by the categorizations typically used in the AI safety community. Our second layer under Reduce X-risk follows the [problem profiles of 80,000 Hours](https://80000hours.org/problem-profiles/) (loss of control, extreme power concentration, catastrophic misuse, gradual disempowerment ([Kulveit et al., 2025](https://arxiv.org/abs/2501.16946)) and great power conflict), with accidents added from the "mistakes" of Google DeepMind's approach to AGI safety ([Shah et al., 2025](https://arxiv.org/abs/2504.01849)). We wrote 281 nodes by hand, many of which can be seen in Figure 4.

![The hand-written top of the map as a tree: AI goes well and the three layers beneath it](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-tree.png)

**Figure 4.** The hand-written top of the map. The root is "AI goes well", and we show the first three layers beneath it. A grey number after a label counts the additional hand-written nodes beneath it. There are 281 hand-written nodes in all, 92 of which are shown here.

This built a foundation that made it easier for an LLM to fit extracted ToCs in, and provided examples of what each layer of the map should look like, which helped the LLMs when they generated groups under nodes. Figure 5 shows how three example ToCs were fit into the map.

![Three extracted theories of change about detecting deceptive alignment, and the part of the map they end up in](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-merge.png)

**Figure 5.** An example of how three extracted ToCs were placed in the map. Steps can be seen merged with other authors' steps (A2, B4 and C2 together, and B1) and with hand-written nodes (A3 and C3). Dashed boxes are groups an LLM added where a parent had too many children. Some links are filled in with missing steps (A2 and C2 to A3 and C3). Sources: [Mark Xu](https://www.lesswrong.com/posts/ocWqg2Pf2br4jMmKA/does-sgd-produce-deceptive-alignment), [Victoria Krakovna on The Inside View](https://theinsideview.ai/victoria) and [martinkunev](https://www.lesswrong.com/posts/jEXfacKpuy87vBYWe/disincentivizing-deception-in-mesa-optimizers-with-model).

The final process we used was:
1. Write the top nodes of the map by hand.
2. Merge all duplicate steps.
3. Place steps one by one into the map, starting with those the LLM can place most confidently.
4. Move links to a more specific parent under the existing parent, if one is available.
5. Create groups for parents with too many children.

By processing the extracted ToCs, we went from 387,672 steps across many extracted ToCs to 230,135 nodes in one map. Table 2 shows where the nodes come from.

**Table 2.** How the 387,672 steps the LLM extracted became the map, read from top to bottom. Left out are steps too vague to place, out of scope (such as capabilities work), from fiction, or with no fitting place.

| **Step** | **Nodes** |
|:--|--:|
| Steps the LLM extracted | 387,672 |
| Hand-written nodes | +281 |
| Steps merged into hand-written nodes | −92,199 |
| Steps merged into other authors' steps | −42,797 |
| Steps judged unrelated and left out | −37,275 |
| Groups added by an LLM | +14,453 |
| Nodes in the map | 230,135 |

An additional challenge was that many extracted ToCs were what we classified as "Support" ToCs, such as raising more money for AI safety, or creating training programs for field-builders. These ToCs would feed into thousands of nodes near the bottom of the map, as they provide the foundational resources on which the rest of the AI safety ToCs are built. Because of this, these ToCs were difficult to fit into the map, so we eventually decided to leave Support as its own first-layer node directly under the root node, "AI goes well".

## Results

Figure 1 shows the whole map, leaving out Support. You can view an interactive version at our [web tool](https://averroeslabs.org/ai-safety-toc-map/).

Looking at the breakdown of which first-layer nodes the extracted ToCs pass through, we find that Reduce X-risk takes 61% of the extracted ToCs, Support 30%, Flourishing 8%, and Reduce S-risk 1%. This indicates that most extracted ToCs aim at preventing X-risk. Within Reduce X-risk, most extracted ToCs pass through Avoid loss of control, and within that through Alignment and Control. The full percentage breakdown across the first three layers of the map is in Figure 6.

![Layered pie with "AI goes well" at the center, the four first-layer nodes in the inner ring, the second-layer nodes in the middle ring and the largest third-layer nodes in the outer ring](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-areas.png)

**Figure 6.** The percentage of extracted ToCs passing through each node in the first three layers of the map. Each extracted ToC is counted once, and its contribution is split equally among the nodes it passes through. The slices with large percentages are broken down further to show which nodes extracted ToCs most often pass through.

These percentages partly reflect the data sources: 42% of the passages came from LessWrong (Figure 9), which over-represents a focus on X-risk, although not by much. In general, Reduce X-risk is the largest first-layer node for every source, so the qualitative claim still holds, even if the specific percentages are not perfectly representative. A breakdown per source is in the appendix.

We also find that the distribution of extracted ToCs across the map's layers has shifted slowly from 2018 to today. Avoid loss of control fell from 53% to a low of 43% in 2024 before recovering to 48%, Prevent misuse and Governance each grew from about 2% of extracted ToCs to about 7%, and Knowledge fell from 12% to 6% (Figure 7).

![Line chart of the share of theories of change in Avoid loss of control, Prevent misuse, Minimize concentration of power, Governance and Knowledge from 2018 to 2026](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-years.png)

**Figure 7.** The percentage of extracted ToCs in five second-layer nodes from 2018 to 2026, and how many extracted ToCs were published in each year.

## Lessons and limitations

The following are lessons and limitations from processing the data into the map.

### There is no agreed measure of a good ontology

We struggled to find a good measure of quality for the map, especially since it contains hundreds of thousands of nodes. This issue is well recorded in prior work on taxonomies and ontologies. Surveys of ontology evaluation conclude that no single approach is best, and that the right one depends on what the ontology is for ([Brank et al., 2005](https://aile3.ijs.si/dunja/SiKDD2005/Papers/BrankEvaluationSiKDD2005.pdf); [Raad and Cruz, 2015](https://doi.org/10.5220/0005591001790186)). The most straightforward way to evaluate an ontology is to compare it with a reference ontology ([Brank et al., 2005](https://aile3.ijs.si/dunja/SiKDD2005/Papers/BrankEvaluationSiKDD2005.pdf); [Raad and Cruz, 2015](https://doi.org/10.5220/0005591001790186)), but we could not find an existing reference ontology for AI safety.

Instead, we judged the map by reading random samples of it as we built it. We wrote and revised the hand-written top ourselves, and an LLM (Claude) did most of the reading of where steps were placed. This kind of judgment is subjective and hard to state as rules, so we consider the quality of the map unknown.

For the final map, Claude read 120 randomly sampled steps and judged whether each sat in the right place: 99 did, 18 were borderline, and 3 were wrong. Two of the wrong ones were claims their authors argue against, placed as if they were aims. This shows that placements look plausible to a careful LLM reader, not that they match what the authors intended.

### Steps come at every level of generality

The extracted ToCs included steps at different levels of generality, which made it difficult to create a rule for merging. Deciding when steps should be merged or placed as children was a judgment call, made by the LLM under our instructions. This means the nodes in the map do not all have a consistent meaning.

Some links indicate that a child node is a subset of the parent node, like "Better CoT monitoring" is a subset of "Better monitoring", while other links indicate that a child node leads to the next node, such as "Better monitoring" leads to "Stopping AI taking dangerous actions".

For future work, we believe the most important change would be to assign a level of generality to each node, and have links within a level indicate "leads to" while links across levels indicate "is a subset of". This would allow the map to retain all the data from its sources while keeping a consistent meaning for its links.

### Most extracted ToCs skip steps

Many of the extracted ToCs were missing steps, and one in six never states a goal at all, so the goal had to be implied from the surrounding text. Evaluators of development programs have reported similar issues in their decades of reviewing ToCs, finding that many ToCs leave out the connections between their steps ([Davies, 2018](https://doi.org/10.1080/19439342.2018.1526202)). Once we merged these into the map, many of the missing steps could be filled in, similar to prior work in which pooling many people's causal maps produced a model of the system comparable to the best scientific understanding ([Aminpour et al., 2020](https://doi.org/10.1038/s41893-019-0467-z)). About two in three extracted ToCs skip at least one step that the map fills in. On average, an extracted ToC has 4.5 steps that make it into the map, and our processing adds 3.1 steps between them (not counting groups). The full distribution of missing steps is in Figure 8.

![Bar chart of how many steps are missing from each theory of change](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-gaps.png)

**Figure 8.** How many steps are missing from each extracted ToC. For each link in an extracted ToC, we find the shortest path in the map between its two ends and count its length as the number of missing steps. We do not count groups, as they are not necessarily skipped steps.

### Half of the ToCs are never labeled as one

Many of the passages we found were not explicitly labeled as ToCs. Grant pages and hand-collected program pages label their ToCs more often than papers and forum posts do, and about half of all passages were not explicitly stated as ToCs. Figure 9 breaks down the passages from each source. This means an LLM has to read every document to find ToCs, which is expensive and introduces false positives that must be filtered out later.

![Bar chart of passages collected from each source, split into those labeled as a theory of change and those made in passing](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-sources.png)

**Figure 9.** The number of passages from each source in Table 1, split into those explicitly labeled as ToCs and those made in passing.

### Fictional ToCs

Because we used an LLM to identify passages that might be ToCs, we included false positives that had to be filtered out during processing. False positives came from sources such as fictional stories, blog posts made on April Fools' Day, and hypothetical thought experiments. It was quite amusing to come across "Civilization avoids the sleeping entity" as a proposed step to avoid X-risk in early iterations of the processing.

Of the 85,901 passages we originally collected, we identified 9,283 as not relevant to this project: 8,409 were about AI but not about AI going well (such as consumer protection or jobs), and 874 were not ToCs at all. Another 1,066 were removed during processing, as fiction, as too vague to place, or as only restating a first-layer node, leaving 75,552 extracted ToCs in the map.

### What may be missing

We only scraped English sources, on sites that were available to AI agents, and left out any sources that were not explicitly related to AI safety. This method also over-represents prolific authors, although the appendix shows that dropping the most prolific authors barely changes the results.

## Related work

ToCs are not new. They come from program evaluation, where since the 1990s funders have asked the programs they fund to spell out how their activities will lead to long-term outcomes. Reviews of that practice found many of the same problems we ran into: ToCs vary widely in form, are mostly written because a funder asked for one, and are vague about how one step leads to the next ([Vogel, 2012](https://www.gov.uk/research-for-development-outputs/review-of-the-use-of-theory-of-change-in-international-development-review-report)).

Combining many people's causal maps into one is also an old idea. Political scientists did it with the cognitive maps of political leaders ([Axelrod, 1976](https://doi.org/10.1515/9781400871957)), and it has since been done with stakeholders' maps of ecosystems. More recently, evaluators have started using LLMs to pull causal claims out of interviews, keeping a word-for-word quote for each link, which is similar to the approach we took ([Powell et al., 2024](https://doi.org/10.1177/13563890231196601); [Powell and Caldas Cabral, 2025](https://doi.org/10.1080/13645579.2025.2591157)).

In machine learning, the closest project we found is [Garg and Fetzer (2025)](https://arxiv.org/abs/2501.06873), who turned 44,852 economics papers into graphs of causal claims and used them to study trends across the whole field. The main difference is that they mapped every claim onto a fixed list of concepts, while we had to build the structure of our map as we went. [Clio](https://arxiv.org/abs/2412.13678) (Tamkin et al., 2024) and [TnT-LLM](https://arxiv.org/abs/2403.12173) (Wan et al., 2024) do build one hierarchy over a large collection of text, but they let an LLM write the whole hierarchy, which we found did not work for our data.

Several parts of our processing also match problems others have already studied. Merging steps is a form of entity matching, deciding when two records describe the same thing, and LLMs are now widely used for it ([Peeters et al., 2025](https://arxiv.org/abs/2310.11244)). The LLMs we used to judge merges and placements have the known biases of LLMs that grade text ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)).

Within AI safety, the closest project is the [AI Safety Theory of Change Tracker](https://github.com/satori-co/toc-tracker) (Satori, 2026). It tracks the ToCs of 49 organizations and researchers, covering far fewer ToCs than we do, but they have a person read and write up each one. Other projects map what AI safety research covers ([Kirchner et al., 2022](https://arxiv.org/abs/2206.02841)), which risks it addresses ([Slattery et al., 2024](https://arxiv.org/abs/2408.12622)), where the field disagrees ([Clarke et al., 2022](https://arxiv.org/abs/2206.09360)) and what experts think its priorities should be ([Bengio et al., 2025](https://arxiv.org/abs/2506.20702)). As far as we could find, none of them collect the reasons the field itself gives for its work at this scale.

## Appendix: Differences between sources

Do different kinds of sources focus on different parts of the map? Tables A1 and A2 split each source's extracted ToCs across the map, counted the same way as Figure 6. The sources mostly agree. Reduce X-risk takes the largest share in every source, and Avoid loss of control is the largest node within it. arXiv papers lean most toward Reduce X-risk (81%), and almost none are about the field's people or money. Manifund leans most toward Support, with more weight on knowledge, people and money than any other source.

**Table A1.** The share of each source's extracted ToCs in each first-layer node, in percent. Each row adds up to 100, and the count is the number of extracted ToCs from that source.

| Source | Count | Reduce X-risk | Support | Flourishing | Reduce S-risk |
|:--|--:|--:|--:|--:|--:|
| LessWrong and Alignment Forum | 32,693 | 65 | 25 | 9 | 1 |
| EA Forum | 11,448 | 45 | 42 | 11 | 2 |
| Organization sites | 15,268 | 58 | 35 | 6 | 1 |
| Blogs and podcasts | 6,378 | 56 | 34 | 10 | 0 |
| arXiv | 6,883 | 81 | 14 | 5 | 0 |
| Manifund | 1,389 | 48 | 43 | 8 | 1 |
| Hand collection | 1,493 | 52 | 40 | 7 | 1 |

**Table A2.** The same shares, broken down into the second-layer nodes under Reduce X-risk and Support. Each group adds up to that source's number in Table A1.

**Reduce X-risk**

| Source | Avoid loss of control | Prevent misuse | Minimize concentration of power | Prevent accidents | Minimize disempowerment | Avoid war |
|:--|--:|--:|--:|--:|--:|--:|
| LessWrong and Alignment Forum | 51 | 6 | 3 | 3 | 2 | 0 |
| EA Forum | 31 | 5 | 5 | 2 | 1 | 1 |
| Organization sites | 38 | 9 | 6 | 3 | 1 | 1 |
| Blogs and podcasts | 36 | 7 | 7 | 2 | 2 | 2 |
| arXiv | 57 | 13 | 3 | 6 | 1 | 1 |
| Manifund | 34 | 5 | 2 | 5 | 2 | 0 |
| Hand collection | 38 | 5 | 4 | 3 | 2 | 0 |

**Support**

| Source | Governance | Knowledge | Time and labor | Influence | People | Resources |
|:--|--:|--:|--:|--:|--:|--:|
| LessWrong and Alignment Forum | 5 | 7 | 5 | 4 | 2 | 2 |
| EA Forum | 10 | 8 | 6 | 7 | 7 | 4 |
| Organization sites | 15 | 6 | 4 | 5 | 3 | 2 |
| Blogs and podcasts | 11 | 6 | 5 | 5 | 4 | 3 |
| arXiv | 7 | 4 | 1 | 1 | 0 | 1 |
| Manifund | 6 | 13 | 5 | 5 | 9 | 5 |
| Hand collection | 9 | 11 | 5 | 6 | 6 | 3 |

## Appendix: How concentrated the sources are

A few prolific authors or websites could set the shape of the map on their own. Figure A1 shows how concentrated the collected passages are. The extracted ToCs come from many people writing in a few places. Half of the passages come from 216 authors and the other half from about 8,400 more. The largest author is Zvi Mowshowitz, with 7.4% across his weekly AI posts. Websites are far more concentrated, because two forums host thousands of authors. No single author sets the shape of the map. The 20 most prolific authors wrote a fifth of all extracted ToCs in the map, but dropping them moves the share through Avoid loss of control by less than one point, and weighting each author equally raises it from 44% to 47%.

![Three curves of the cumulative share of passages supplied by the largest websites, authors and documents](https://averroeslabs.org/blog/ai-safety-theories-of-change/fig-concentration.png)

**Figure A1.** How concentrated the 85,901 collected passages are. Each curve ranks one kind of contributor (websites, authors or documents) from largest to smallest and shows the share of all passages that the largest x% of them supply. The marker on each curve is the largest 10%. The dotted grey diagonal is what every curve would be if all contributors supplied the same number, so the further a curve bows above it, the more the largest contributors supply. Where a page names no author, its site counts as the author, and Zvi Mowshowitz's two names are counted as one.

## How to cite

Jason Fantl. *The Collective Theory of Change of AI Safety.* Averroes Labs, December 2026. https://averroeslabs.org/blog/ai-safety-theories-of-change/

```bibtex
@misc{fantl2026tocmap,
  title  = {The Collective Theory of Change of AI Safety},
  author = {Fantl, Jason},
  year   = {2026},
  month  = dec,
  publisher = {Averroes Labs},
  url    = {https://averroeslabs.org/blog/ai-safety-theories-of-change/},
  note   = {Data and code: https://github.com/AverroesLabs/ai-safety-toc-map}
}
```
