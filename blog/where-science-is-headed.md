# Let's talk about where science is headed and where we want it to go

Jason Fantl, Averroes Labs · 15 December 2026

[PDF](https://averroeslabs.org/blog/where-science-is-headed.pdf) · [Web page](https://averroeslabs.org/blog/where-science-is-headed/)

*This post was prompted by my attendance at the debate "Is human science dead?" at the NeurIPS 2026 workshop "[AI & Science: Evolution or Extinction?](https://aiscik.github.io/)", and my resulting concern that we need to have more conversations around the future of science.*

Scientists are watching as their profession is being automated, some with dismay, and others with celebration. Their menial tasks are now done by the computer, but how far will this go? Just a year ago it was typical to hear skepticism about the automation of science. Now, [a famous open math problem is solved every few days](https://www.lesswrong.com/posts/SXH88HHG4kcSdAe3J/quantifying-the-mathocalypse), and METR estimates that Anthropic's models are improving [about twice as fast as before](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) while [Claude writes most of the company's code](https://www.anthropic.com/institute/recursive-self-improvement). Now, conversations about the future of science are filled with uncertainty.

We need to talk about AI and science. We should clarify what we expect to happen, what we want to happen, and how we can make that happen. I believe that AI is separating discovery from understanding. Most R&D money is motivated by applications, which require discoveries but not human understanding, so I expect most funding will go into automating discovery while human understanding diminishes. I want a world where we can trust the research being produced and humans can steer its direction. We should build scalable alternatives to peer review, require publications to be human-readable, and teach our scientists to formulate Theories of Change that let them direct the way in which automated research programs impact the world.

Before we dive deeper into what the future of science looks like and what we should do about it, we will explore what science is.

## What is science?
Consider aliens (or [metahumans](https://gwern.net/doc/fiction/science-fiction/2000-chiang.pdf)) with different brain structures. They are sophisticated aliens, interacting with the universe and running experiments to test their hypotheses against reality. Unfortunately, we can't understand any of their reasoning since they use vastly different ontologies from our own. Would we call this science? Keep in mind, they can still send us a blueprint for a fusion reactor to power our homes; we just won't understand how it works.

This is happening today in mathematics. AI is generating [proofs that no human yet fully understands](https://spectrum.ieee.org/riemann-ai-proof), but our tools confirm the results are correct. Is this science?

This question highlights the fact that science is made up of many parts. In particular, science is discovering better models of systems, and humans understanding those models. Historically, these two purposes were intertwined. In order for humanity to identify new and better models, someone had to first understand the existing models and then build off them using the scientific method. Human understanding gated discovery. But once we meet aliens, or create an AI, which can understand where humans cannot, the two steps are separated. For the rest of this post we will call these two steps ***discovery*** and ***understanding***[^rymuxup3djl].

![](https://averroeslabs.org/blog/where-science-is-headed/fig-1.png)

For completeness, note that there is a third loop created by empirical observation leading to discovery, where no understanding by any entity is required. An example of this would be noticing the sky is blue, but not knowing why. For our discussion, *discovery* and *understanding* are the most relevant components of science. Now that we have a frame for the discussion, we can begin with where we expect science to go.

## Where is science headed?
A productive conversation about the future should start by clearly laying out the issue that prompted the conversation in the first place. Many conversations I have seen around AI-in-science don't do this, and we need to encourage it. So, to start, what is the issue?

Today, AI is solving math problems, writing our code, making our plots, and cleaning up our papers. There is concern that AI may soon also design the experiments, fully write up the papers, and choose the next most promising research question. That is to say, it seems possible that within a few years, AI will be better at every step of the research process than a scientist.

If we believe that AI will eventually be better than scientists in every aspect, as the capability trend lines seem to indicate, then it is unclear if humans will play a role in science at all. It will not be up to academia, the traditional arbiters of science, to decide what capabilities models will achieve; academia must adapt to whatever circumstance it finds itself in. We need to discuss what will happen in the world and prepare for that.

If AI is able to fully automate science, then *discovery* and (human) *understanding* will fully decouple. The separation of these processes will enable them to be given different resources and run at different speeds. In particular, science is driven by its funding, which we consider next with respect to how much will be dedicated to *understanding* versus *discovery*.

### Resource allocation

People will always be free to *understand*, just as people are always free to smash rocks together. But we care about whether there exists infrastructure to provide humans the ability to pursue *understanding* as a profession. If science splits in two, we should estimate how the existing resources will be divided between funding human *understanding* and funding applicable research results.

We will look at R&D funding in the US, alongside its publicly listed motivation. The motivation will give us an idea of where we expect the money to be re-allocated. If funders must choose between slow *discovery* with *understanding* and fast *discovery* without it, which do we expect them to choose? There is no clear way to model this, as we do not know whether institutions will want AI-generated results to be understood by humans, say for liability, or whether, for example, automated testing will be sufficient to deploy AI discoveries. We will look at what funding is motivated by applications and which is motivated by human understanding, and take this as an initial best guess.

<details><summary>Table of funding sources and their stated motivations</summary>

| Funder | 2023 ($B) | Stated motivation |
| --- | --- | --- |
| Business | 709 | Profit from new products and processes, mostly development (79%). Firms also fund research to get early access to new science and to absorb what others discover ([Rosenberg 1990](https://doi.org/10.1016/0048-7333(90)90046-9); [Cohen and Levinthal 1989](https://doi.org/10.2307/2233763); [NCSES 2023](https://ncses.nsf.gov/pubs/nsf25353)). |
| Federal: national defense | 90.1 | DoD: “provide the military forces needed to deter war and ensure our nation’s security” ([performance.gov](https://performance.gov/agencies/dod)) |
| Federal: health | 42.4 | NIH: knowledge of living systems applied “to enhance health, lengthen life, and reduce illness and disability” ([NIH](https://nih.gov/about-nih/what-we-do/mission-goals)) |
| Federal: general science and basic research | 12.2 | NSF Act: “to promote the progress of science,” and to advance national health, prosperity, welfare and defense ([NSF Act 1950](https://www.nsf.gov/about/history/archives.jsp)) |
| Federal: space | 9.7 | NASA Act: space activities are needed for “the general welfare and security of the United States,” and their first listed objective is “the expansion of human knowledge” ([51 U.S.C. 20102](https://uscode.house.gov/us/usc/t51/subtitleII-chapter201.html)) |
| Federal: energy | 5.7 | DOE: “accelerate discovery science, strengthen national security, and drive energy innovation” ([DOE](https://www.energy.gov/mission)) |
| Federal: commerce | 2.8 | NIST: “promote U.S. innovation and industrial competitiveness” ([NIST](https://nist.gov/about-nist)) |
| Federal: agriculture | 2.4 | USDA ARS: “delivers scientific solutions to national and global agricultural challenges” ([ARS](https://ars.usda.gov/AboutUs/AboutUs.htm)) |
| Federal: transportation | 1.5 | DOT: “the safest, most efficient and modern transportation system in the world” ([DOT strategic plan](https://www.transportation.gov/sites/dot.gov/files/docs/mission/administrations/office-policy/304866/dot-strategic-plan-fy2018-2022.pdf)) |
| Federal: veterans | 1.2 | VA: “improving the lives of Veterans and all Americans through health care discovery and innovation” ([VA Research](https://www.research.va.gov/about/default.cfm)) |
| Federal: other (environment, education, justice, international, income security) | 4.2 | Each agency’s own mission |
| Universities’ own funds | 29  | Mostly research they choose themselves, such as startup money for new faculty. The rest pays overhead on outside grants, so it follows those grants’ reasons ([NCSES HERD](https://ncses.nsf.gov/pubs/nsf25314)) |
| Nonprofits | 21  | Donor missions, mostly medicine: 72% of nonprofit R&D is biological, biomedical and health sciences ([NCSES FY2023](https://ncses.nsf.gov/pubs/nsf25355)). Some foundations, such as Simons, fund science for its own sake; at most $12B of nonprofit money goes to basic research ([NCSES National Patterns, table 7](https://ncses.nsf.gov/pubs/nsf25326)). |
| State and local governments | 7   | Economic development: states fund university research to draw in federal money and firms ([NBER](https://www.nber.org/chapters/c13046.pdf)); state agencies fund their own missions, led by health at $1.3B of $3.0B ([NCSES FY2023](https://ncses.nsf.gov/pubs/nsf25308)) |

Data from [*National Patterns of R&D Resources: 2022–23 Data Update*](https://ncses.nsf.gov/pubs/nsf25326) (NSF 25-326, tables 6 and 7) and [*Federal R&D Funding, by Budget Function: FYs 2023–25*](https://ncses.nsf.gov/pubs/nsf25310) (NSF 25-310, table 1).

We count money as motivated by understanding if its funder's stated purpose could include understanding for its own sake, rather than only a mission such as health or defense. Across all R&D, that is federal general science ($12.2B), NASA's basic research (about $4.6B, from [table 4](https://ncses.nsf.gov/pubs/nsf25310/assets/data-tables/tables/nsf25310-tab004.pdf), scaled to match the federal rows above), research that universities choose to fund themselves (about $20B of their $29B), and nonprofit basic research (at most $12B). The total is $49B of $938B, or 5.2%. About $625B of U.S. R&D is experimental development rather than research ([NCSES](https://ncses.nsf.gov/pubs/nsf26314)). Leaving that out gives $49B of the $312B spent on basic and applied research, or 16%.

For university math and statistics, we count NSF ($252M), NASA's basic research (about $48M), nonprofits ($53M), and the part of universities' own funds that pays for research they choose, rather than for costs left over from outside grants. HERD does not report that part for math, so we estimate it. Across all fields it is 69% of universities' own funds, which for math would be $203M of $293M. HERD also does not split NASA's $101M for math by type of research, so we assume the same basic research share as NASA overall, 47%. The total is $556M of $1,061M, or 52%.

</details>
The main takeaway is that most R&D funding is motivated by the real-world applications it produces. By our measure, about 5.2% of U.S. R&D funding in 2023 was motivated by human understanding, or 16% if we focus just on funding for research and leave out experimental development (the R and D of R&D).

![](https://averroeslabs.org/blog/where-science-is-headed/fig-2.png)

But, research applications also require trust, which is often built on human *understanding*. It is not clear how much application-focused funding would immediately be directed to AI without regard for human *understanding* because of this requirement for trust.

I suspect most institutions will find ways to trust results in spite of human *understanding*. This will play out at different speeds in different fields. Math can be formally verified by a computer, so it has already solved this issue. Computer science can be tested by running code, so it will quickly follow. Parts of physics can be solved mathematically, and some parts tested in simulation, while others must be tested in physical experiments. Physical tests take longer, but time is not the key issue here, it's the dependence on human *understanding*. Medicine may be slow, but it's a prime example of how we are willing to skip *understanding* in favor of sufficient testing. The FDA does not require anyone to know how a drug works, it just has to pass testing. Sure, if the mechanism is unknown, [the label has to say so](https://www.law.cornell.edu/cfr/text/21/201.57), but the drug can still be approved. If the rest of science follows this pattern, money will redirect to AI wherever a vast number of tests can be implemented, and eventually most science funding will go to research that no human needs to *understand*.

We will get an early signal of how this might play out in mathematics, where *discovery* has already begun to outrun *understanding*. Math funding is more balanced, about half (52%) of U.S. university R&D spending in math and statistics is motivated by *understanding* (HERD FY2023, tables [3](https://ncses.nsf.gov/pubs/nsf25314/assets/data-tables/tables/nsf25314-tab003.pdf), [13](https://ncses.nsf.gov/pubs/nsf25314/assets/data-tables/tables/nsf25314-tab013.pdf), and [14](https://ncses.nsf.gov/pubs/nsf25314/assets/data-tables/tables/nsf25314-tab014.pdf)), so we should expect only half of the money to be redirected to AI.

Note that I do not believe humans will be out of a job, at least in the short term. Academia will likely still be the most efficient producer of research, even as humans stop understanding the results. Scientists will be the most experienced "research managers" of agents. They will be some of the earliest adopters of agents for research, so they will be able to produce more than others using automated researchers. I could see businesses continuing to fund labs, but with the expectation that discoveries must be produced at a faster rate than what an average person could produce with AI. In this sense, scientists would act more like consultants. This heavily depends on whether academics have access to the most capable models. The benefits from a more capable model would likely outweigh academics' expertise in guiding models, and the best researchers may just be frontier labs.

Now that we have a vague idea of how science funding will shift, we can create informed visions for the future of science.

## What do we want science to look like?
*A note: While we are focused here on science specifically, I believe the most pressing issue today is not science alone but the fact that science is one of the primary driving factors behind the capability improvements we see in models. We are creating an entity that will be more intelligent than us, and in doing so we are placing ourselves in grave danger. What happens to science is something we should be concerned about and talking about, but I am keeping in mind that it is an incidental concern to the more important goal of the preservation of humanity.*

**Me**: I have a bias towards *understanding.* I am a researcher, I self-selected for a profession motivated primarily by a passion for *understanding*. In my ideal world, people are given the resources to pursue *understanding* for its own sake, not simply as a hobby in one's free time. Unfortunately, I think this outcome requires that we first solve alignment and guide AI to bring about a post-scarcity world, or that we ban AI and revert to our old system in which *discovery* depended on scientists *understanding*. Both of these seem unrealistic. In a more realistic setting, as described in the previous section, where funding de-prioritizes human *understanding*, I believe we should aim to maximize two things: **trust in research** and its applications, and ensuring that **research can be steered**, so that research directions can be chosen with respect to humanity's needs. We also want to retain whatever *understanding* we can, as that is what enables human oversight of research. Without oversight, we may not notice if the research is wrong or serving the wrong goals.

**Math**: Terence Tao, one of the most famous living mathematicians, has [begun to emphasize](https://teorth.github.io/tao-web/slides/age-of-ai-icm-2026.pdf) that math is about *understanding*, not just *discovering* if theorems are true or not, often quoting [Thurston](https://arxiv.org/abs/math/9404236). This stance goes back to at least Aristotle, who said in ~350 BCE that "Knowledge of the fact differs from knowledge of the reasoned fact" ([Aristotle, *Posterior Analytics*, trans. G. R. G. Mure, Book I, Part 13](https://classics.mit.edu/Aristotle/posterior.1.i.html)), and ranked knowledge "desirable on its own account and for the sake of knowing it" above knowledge sought for its results ([Aristotle, *Metaphysics*, trans. W. D. Ross, Book I, Part 2](https://classics.mit.edu/Aristotle/metaphysics.1.i.html)). Today, in response to the automation of theorem generation, Tao has called on the field to [elevate exposition](https://teorth.github.io/tao-web/slides/age-of-ai-icm-2026.pdf) and put less weight on being first to a proof. In a world where *discovery* is automated, it can no longer be the measure of human achievement; instead, we measure contributions to *understanding*, which typically take the form of exposition[^ubecop1fvpd]: blog posts, textbooks, and classes.

**The public**: The general public may not care at all. To most people, science was already a black box built on trusting people they had never met. The transition from humans doing science to AI doing science will, to first order, only directly affect scientists themselves. We will go from roughly [0.1%](https://www.unesco.org/reports/science/2021/en/statistics) of the world's population doing research to 0.0%. This situation echoes the experience of "computers", a term originally defining a job title for people who calculated by hand. The machines replaced the workers and took the name, and few people noticed, other than the computers themselves. The public would likely not experience much change if scientists got replaced, except for the downstream effects of science speeding up. I can imagine the public would support science becoming an automated process that maximizes for real-world impact, as that is primarily what they care about.

**Business**: Businesses care about science insofar as it drives profit. Similar to the public, they optimize for real-world applications, with little regard for *understanding* for its own sake. Because of this, I suspect businesses would want science to utilize AI at every opportunity, replacing scientists with AI and discarding *understanding*.

**Government**: The government's incentives are mostly aligned with the general public's, with some additional concerns such as national security and education. One reason the government may be interested in funding *understanding* for its own sake is to improve how robust society is, maintaining some number of scientists in case something goes wrong. My guess is the government would primarily like to see improvements in medicine, energy, transport, agriculture, and commerce, which all benefit from accelerated *discoveries*, but the government will also want a society resilient to technological failures, which requires the existence of some scientists.

I am curious to hear what other people believe science should look like in the future. Should we fight to keep humans in science? Should we allow human *understanding* to decouple from *discovery*? Perhaps you disagree that AI will surpass human scientists. Then your vision would look very different from my own. What do you want science to look like?

## What should we do?
Answers here will obviously depend on what you want science to look like, so I will answer for my vision under what I consider a realistic future.

I believe we should prepare now for most of science to be automated, as that is where most funding will move. In particular, I think we should improve:

*   **Trust**: We should improve our scientific infrastructure for evaluating research quality and impact. Peer review is infamously [flawed](https://pmc.ncbi.nlm.nih.gov/articles/PMC1420798/), and will be increasingly problematic as the volume of research accelerates, which we already see [today](https://www.lesswrong.com/posts/43yxfaejsrZi7cDff/ai-in-research-and-publishing-sep-2026). Metascience has [already surveyed](https://www.lesswrong.com/posts/otoPaykRRAkjfzpHN/reviewing-failure-modes-in-science-as-we-prepare-for-ai) many of these issues for us; it is simply now more pressing that we solve them. I propose implementing automated peer review and automated replication as a requirement for publication, although we will have to solve [many challenges](https://www.lesswrong.com/posts/WgroAK7N3jAfBBpct/autonomous-researchers-will-strain-peer-review-funding-and) to do so. We should also require publications to be human-readable, either through better AI training and/or readability tests before publication, so that humanity retains some oversight of science.
*   **Steering**: I believe one of the most important skills that scientists should learn today is creating what are known as Theories of Change (ToC). A ToC is a map that back-traces from some desired outcome. For example, this might be "Reduce global hunger", and then the ToC will show steps that feed into that goal, such as "Extra food is shipped to food-scarce areas", and steps feed into those, such as "Genetically modify food to spoil slower", or "Expand the supply chain". Eventually this tree bottoms out at small actionable steps, which would be the research that AI would work on. This task would be well suited for scientists because their understanding would allow them to build the deepest trees and enforce the most guidance. Every step left unspecified in the ToC would be a decision the AI makes for us, and even if AI could create and choose ToCs effectively, humanity's goals are not something the AI should be given discretion over. Humanity's goals should be humanity's to set, otherwise science will serve the AI's imperfect representation of humanity's goals.

## Conclusion
Science is in a state of radical transformation, and we need to talk about where it is headed and what we want it to look like. We must address the fact that science is influenced by many sources, especially its funding, which itself is driven by separate motivations. In my estimation, most funding is driven by the applications of science, and therefore will readily flow to AI-driven science while leaving human *understanding* behind. Perhaps this is wrong. If it is right, it is my belief we should start rebuilding our scientific infrastructure for enabling trust at scale, keeping research readable so that humans can oversee it, and training our scientists to motivate and outline full research programs, from actionable research projects up to real-world impact.

If you have thoughts or would like to talk, please reach out to [jason@averroeslabs.org](mailto:jason@averroeslabs.org). I am always happy to chat. I am also working on some of the solutions I proposed, so please reach out if you have interest in collaborating.

[^rymuxup3djl]: This is separate from Reichenbach's split between [discovery and justification](https://plato.stanford.edu/entries/scientific-discovery/#DistBetwContDiscContJust). He considers how a model is found and how it is checked, we consider whether a model is found and whether any human understands it.

[^ubecop1fvpd]: I believe AI will eventually surpass humans in exposition as well. It is unclear what would be left for mathematicians in such a world.

## How to cite

Jason Fantl. *Let's talk about where science is headed and where we want it to go.* Averroes Labs, December 2026. https://averroeslabs.org/blog/where-science-is-headed/

```bibtex
@misc{wherescienceisheaded,
  title  = {Let's talk about where science is headed and where we want it to go},
  author = {Fantl, Jason},
  year   = {2026},
  month  = dec,
  publisher = {Averroes Labs},
  url    = {https://averroeslabs.org/blog/where-science-is-headed/}
}
```
