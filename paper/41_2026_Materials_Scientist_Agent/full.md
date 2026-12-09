Under review as a conference paper at ICLR 2027

000
001
002
003
004
005
006
007

T HE M ATERIALS S CIENTIST AGENT: R EINFORCE MENT L EARNING FOR C RYSTAL D ISCOVERY
Anonymous authors
Paper under double-blind review

008
009
010
011
012
013

A BSTRACT
Discovering new inorganic crystals can be seen as a search problem, where the
evaluation reveals if a candidate is stable, but not how to improve it. For this
purpose, we develop an LLM-based agent and train a 4B model to do targeted
materials search. We give the model computational tools, have it propose candidates in a Wyckoff representation, check their novelty, and evaluate their stability
and properties over multiple turns. To stop the agent from resubmitting one good
material, we score a group of attempts together and split credit between repeated
structures. We evaluate on in-domain compositions from MP-20, out-of-domain
from WBM, and band-gap targets, judging every structure with MLIPs not used
in training. Reinforcement learning nearly doubles the rate of stable, unique, and
novel (S.U.N.) structures over supervised fine-tuning, on known and unknown
compositions, and the resulting 4B agent outperforms GLM-5.3 Flash and nearly
matches Gemini 3.1 Pro, the teacher model. For band-gap targets, it finds up to 7×
more S.U.N. wide-gap materials than a state-of-the-art language model for crystal generation. We also show how the agent can be used to search for lead-free
perovskites for solar cells.

014
015
016
017
018
019
020
021
022
023
024
025
026
027
028
029
030
031
032
033
034
035
036
037
038
039
040
041
042
043
044
045
046
047
048
049
050
051
052
053

1

I NTRODUCTION

The discovery of new materials with certain properties is central to advances in energy conversion
(Green et al., 2014; Zhao et al., 2020), electronics (Chhowalla et al., 2016), and structural engineering (George et al., 2019). For inorganic crystals, this requires navigating a large space of chemical
compositions and atomic arrangements to identify structures that are both stable and suited to a desired application. This search is inherently iterative, where scientists start from known materials,
propose candidates, evaluate their properties, and refine their hypotheses.
AI agents use language models to select and execute actions towards a goal, interacting with external
tools and using their feedback to decide their next action (Yao et al., 2023). This loop makes them
a great fit for scientific workflows that require iterative reasoning and evaluation. In the context of
materials design, an agent can combine tools from information retrieval, crystal structure generation,
or computational property prediction.
Computational approaches have accelerated materials discovery through several directions. Graph
neural networks predict crystal stability and guide candidate selection through active learning, as
in GNoME (Merchant et al., 2023). Diffusion-based generative models, such as MatterGen (Zeni
et al., 2025), propose crystal structures conditioned on desired properties, while language-model approaches such as PLaID++ (Xu et al., 2025) improve crystal generation through post-training. More
recently, MatAgent (Takahara et al., 2025) combines structure generation and property prediction
tools in an iterative, feedback-driven workflow.
Building on these advances, effective materials discovery requires learning how to guide the model
to search relevant areas of crystal space. While evaluating a candidate can indicate whether it is
promising, it does not directly provide a signal on how to improve it or which structure to explore
next. The underlying problem is therefore how to use feedback from individual evaluations to guide
a search toward diverse, previously unknown materials. This raises our main questions: Can an AI
agent learn to turn computational feedback into an effective strategy for crystal discovery? And can
reinforcement learning teach the language model to recursively improve its discovery?
1

Under review as a conference paper at ICLR 2027

Submit final design

054
055
056
057
058
059
060
061
062
063
064
065
066
067
068
069
070
071
072
073
074
075
076
077
078
079
080
081
082
083
084
085
086
087
088
089
090
091
092
093
094
095
096
097
098
099
100
101
102
103
104
105
106
107

Tools available to the agent
DESIGN PROMPT

Choose a tool

“Find a stable crystal
with a band gap
near 1.5 eV.”

retrieve_
materials

LLM policy
Reason · select tool
SFT → RL

Example property target
Condition on elements, formula,
band gap or bulk modulus

MP lookup

propose_
structure

substitute_
element

Wyckoff → cell

Edit one site

No evaluation cost

Final crystal

Tool result
+ budget left

check_
novelty

evaluate_
structure

Property
prediction

vs. known
No eval. cost

Relax +
MLIP energy
8 / episode

Band gap

Reward

Component weights
Validity
Stability
Novelty
Group diversity
S.U.N. marginal
Submission
Band-gap target
Bulk target

State: candidates · evaluations used
turns left · submission

Policy update · GRPO · training only

1.0
4.0
0.5
1.5
1.0
0.5
0.5
0.5

R = Σᵢ wᵢ rᵢ

(a) Training of the agent over multiple turns and tools until it submits a crystal, scored by the reward.
Prompt: “Propose a thermodynamically stable inorganic crystal structure composed only of the elements: Cd, Cu, S, Sn, Zn. Maximum 20 atoms per primitive cell.”
1–3

4

5

6–7

8

9

10

Retrieve

Propose

Check

Substitute

Check

Evaluate

Submit

Explore known phases

Build a candidate

Compare with database

Replace one atom

Check the new crystal

Relax and score

Return final design

E

Zn

Cd
composition

Cu–Zn–Sn–S
Cu–Cd–Sn–S

Cu₂ZnSnS₄

Known

Cu₂CdSnS₄

Novel

+11 meV/atom

Cu₂CdSnS₄

16-atom cell

Database match

One site changed

No database match

Energy above hull

Submitted

Cu

Zn

S

Sn

Cd

(b) Sample episode of multiple turns in the agent.

Figure 1: Framework of the LLM-based agent to discover crystals with computational tools.
In this work, we develop an LLM-based agent framework to discover inorganic crystal structures,
and train a Qwen3.5-4B model (Bai et al., 2023) on it. The agent interacts with the environment
through tools that allow it to retrieve known structures, propose candidates in a Wyckoff-based
text representation, substitute elements, check novelty, evaluate stability and target properties, and
submit a final structure. We evaluate this agent’s capabilities across open-ended crystal discovery,
composition-conditioned design, and property-conditioned band gap generation. The implemented
reward combines structural validity, constraint satisfaction, stability, novelty, and diversity, encouraging the agent to discover promising materials rather than repeatedly generating the same candidate.
In our experiments, reinforcement learning nearly doubles the rate of stable, unique, and novel
(S.U.N.) structures compared with SFT, mostly by learning to use more search budget. This gain
holds for compositions from WBM that the agent never saw during training, and brings our 4B
model close to Gemini 3.1 Pro, its teacher model. We judge all structures with held-out MLIPs not
used in training, and validate a subset of the model’s discoveries with DFT, where 23 out of 24 lie
close to the hull. For band-gap targets, the agent finds several times more S.U.N. materials than
PLaID++ (Xu et al., 2025). Finally, we demonstrate the agent’s usefulness in real world materials’
design, where our agent searches for lead-free perovskites for solar cells.
Our contributions are summarized as follows:
• An LLM-based agent for crystal discovery. We build an environment where an agent can look
up known materials, propose new structures as text, check whether they are novel, and estimate
their stability and properties before submission.
• A small agent that competes with larger models. We train Qwen3.5-4B with fine-tuning and
then reinforcement learning, with a reward that scores attempts together so that repeating a material is penalized. It nearly matches Gemini 3.1 Pro on composition-conditioned discovery, and
DFT confirms almost all the discoveries we check.
• Conditioned materials discovery. For band-gap targets, the agent finds up to seven times more
stable, unique, and novel wide-gap materials than the previous best language model, and we use
it to search for lead-free perovskites for solar cells.
2

Under review as a conference paper at ICLR 2027

108
109

2

110
111
112
113
114
115

Generative Models for Crystal Structures Previous works, like CDVAE (Xie et al., 2022), used
variational autoencoders to generate crystals by learning the distribution of known stable materials
and sampling from it, later replaced by diffusion and flow matching (Jiao et al., 2023; Miller et al.,
2024). MatterGen (Zeni et al., 2025) added conditioning on a target property. In all of them a
structure is produced in one pass, so what a stability calculation says about it cannot change how the
next one is generated.

116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161

R ELATED W ORK

Language Models for Crystal Generation With the growing capabilities of language models,
they can now write the structure as text. To take advantage of this, practitioners fine-tune them
to produce it either as a CIF file (Antunes et al., 2024; Gruver et al., 2024) or through Wyckoff
representations, which encode the symmetry of the crystal and make the output shorter (Zhu et al.,
2024; Kazeev et al., 2025). PLaID++ (Xu et al., 2025) is closer to our work as it post-trains a model
on preference pairs ranked by an interatomic potential, so the model does learn from computational
feedback. The feedback is collected in advance and at inference time the model writes a single
structure. MatExpert (Ding et al., 2025) fine-tunes LLMs for a retrieve, modify and generate pipeline
that mimics human experts, but also runs it in a single pass, with no evaluation feedback and no
reinforcement learning.
LLM Agents for Science LLM Agents use tools and reason on their feedback (Yao et al., 2023).
There is a great interest to connect them to scientific tools so they can run autonomous scientific
workflows. ChemCrow (M. Bran et al., 2024) and Coscientist (Boiko et al., 2023) plan and run
chemistry experiments, LLaMP answers materials questions by querying the Materials Project (Chiang et al., 2025), and MatAgent alternates between generating a structure and predicting its properties (Takahara et al., 2025). MatLLMSearch (Gan et al., 2025) and LLEMA (Abhyankar et al.,
2026) place off-the-shelf LLMs in an evolutionary loop, guided by stability feedback from an interatomic potential or by surrogate property models with memories of past successes and failures in the
prompt, and SparksMatter (Ghafarollahi & Buehler, 2025) uses GPT-4-family agents to orchestrate
pretrained tools, leaving reinforcement learning to future work. These works show how tool feedback helps. However, they all prompt fixed models that lose the information learned after every run,
so the search strategy lives in the prompt or in an external loop rather than in the model’s weights.
Reinforcement Learning for Molecular Design and Tool Use Reinforcement learning has been
proven effective in molecular design for some use cases. Olivecrona et al. (2017) optimizes a policy against a computed score and GFlowNets (Bengio et al., 2021) were introduced to find many
different good candidates rather than a single best one, which is what our reward also aims for. Separately, reinforcement learning with verifiable rewards is now standard for post-training language
models (Shao et al., 2024; Guo et al., 2025), including multi-turn settings where the model calls
tools and is rewarded at the end (Jin et al., 2025). In our work, we bring the two together and train a
language model to search for crystals with tools.

3

BACKGROUND

Crystallography A crystal consists of atoms arranged in a repeating three-dimensional pattern.
Its unit cell is described by three lengths (l1 , l2 , l3 ), three angles (θ1 , θ2 , θ3 ), and the elements and
positions of its atoms. Each atom has an element ei and fractional coordinates (xi , yi , zi ) relative
to the cell. Symmetry makes this description more compact. A crystal’s space group specifies operations that relate different atomic sites, while Wyckoff positions allow these sites to be described
through representatives (Hahn et al., 1983). Applying the symmetry operations recovers the remaining atoms. This provides a compact text representation for language models, as used in PLaID++
(Xu et al., 2025).
A proposed structure must be evaluated to determine whether it is energetically favorable. First, its
atomic positions and cell are adjusted to a local energy minimum, a process called relaxation. Its
energy can then be compared with competing materials of the same overall composition. The energy
above the convex hull, Ehull , measures the difference per atom from the lowest-energy combination
of reference materials. A positive value means that decomposition could lower the energy, although
3

Under review as a conference paper at ICLR 2027

162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215

some such structures can persist in a metastable state (Sun et al., 2016). Density functional theory
(DFT) provides the energies, forces, and stresses needed for these calculations, but is expensive for
large numbers of candidates. Machine-learned interatomic potentials (MLIPs) approximate these
quantities using models trained on DFT data, making repeated evaluations practical (Yang et al.,
2024; Fu et al., 2025; Rhodes et al., 2025).

Reinforcement Learning in LLMs Reinforcement learning (RL) trains a language model to generate responses that receive higher rewards. Given a prompt x, the model, or policy πθ , generates a
response y, and a reward function scores it. Unlike supervised fine-tuning (SFT), which teaches the
model to imitate demonstrations, RL updates the model toward responses with higher scores. Group
Relative Policy Optimization (GRPO) (Shao et al., 2024) samples G responses to the same prompt
from the previous policy πold and compares each reward Ri with the rest of the group through the
normalized advantage Âi = (Ri − R̄)/σR , where R̄ and σR are the group’s mean and standard
deviation, so that responses better than average get a positive advantage. Its objective is
[︄
Li [︂
G
(︂
)︂
1 ∑︂ 1 ∑︂
JGRPO (θ) = E
min ρi,t Âi , clip(ρi,t , 1 − ϵ, 1 + ϵ)Âi
G i=1 Li t=1
(1)
]︄
]︂
− βDKL (πθ ∥πref )i,t ,
where the expectation is over prompts and sampled responses, Li is the length of response i, and
ρi,t = πθ (yi,t | x, yi,<t )/πold (yi,t | x, yi,<t ) is the ratio of the current and previous policies’ probabilities for token yi,t . Maximizing this objective encourages tokens from higher-reward responses
and discourages those from lower-reward responses. Clipping with ϵ limits the incentive for large
probability changes. The Kullback–Leibler (KL) penalty, weighted by β, discourages the policy
from moving too far from a reference model πref .

4

M ETHOD

We train a language model to search for new crystal structures using computational tools (Figure 1).
The agent can propose a candidate, evaluate it, and use the result to decide what to try next. Training
starts with examples of this process, followed by reinforcement learning that rewards the quality and
diversity of the structures found.
4.1

P ROBLEM F ORMULATION

A task is a prompt x asking for a stable inorganic crystal. The prompt may add a constraint c: a set
of elements or a chemical formula (composition-conditioned tasks), or a band-gap range (propertyconditioned tasks). In unconditional tasks, the agent chooses both the composition and the structure.
Appendix A.4 shows example prompts.
The agent πθ solves a task in an episode of at most T turns. At each turn, it writes its reasoning
and calls tools, and the tool results are added to the conversation. The episode ends when the agent
submits a structure s. We count s as a discovery if it is (i) stable, Ehull (s) ≤ δ; (ii) novel, meaning
it matches no known structure; and (iii) consistent with c. Finding the same material twice counts
as one discovery, so the goal is for repeated episodes on the same prompt to find as many different
discoveries as possible.
4.2

AGENT AND E NVIRONMENT

The agent decides which tools to call and in what order. A typical episode retrieves known materials
related to the request, proposes a candidate, checks that it is new, evaluates its stability, and then
revises the candidate or submits it. Candidates are stored under identifiers, so the agent can return
to any structure proposed earlier in the episode. Appendix B.3 shows a complete episode. The tools
support the following actions:
4

Under review as a conference paper at ICLR 2027

216
217

• Retrieve: look up Materials Project entries for a formula or set of elements, including their
stability and available properties.

218
219
220
221
222
223
224
225
226
227
228
229
230
231
232
233
234
235
236
237
238
239
240
241
242
243
244
245
246
247
248
249
250
251
252
253
254
255
256
257
258
259
260
261
262
263
264
265
266
267
268
269

• Propose and modify: create a candidate in the Wyckoff representation described in Section 3, or replace an element at an atomic site in an existing candidate. Both actions check
charge balance.
• Check novelty: compare a candidate with known Materials Project structures of the same
composition.
• Evaluate: relax a candidate with the reward MLIP, EquFlashV2, and return its formation
energy and energy above the hull. A separate tool predicts its band gap.
• Submit: select one candidate as the final answer and end the episode.
Only charge-balanced candidates can be evaluated or submitted. Since relaxation and property calculations are expensive, each episode has a limit on the number of turns T and on successful calls to
each of these tools. The stability tool uses the same potential and relaxation settings as the reward
calculation, so its feedback directly informs the agent about the quantity being optimized.
4.3

R EWARD D ESIGN

The goal is to reward the agent when finding structures that are stable, novel, and satisfy the request.
Scoring each candidate independently, however, can reward repeated discoveries since an agent may
receive a high score for submitting the same material across many episodes. Our reward therefore
considers both the quality of a candidate and whether it adds a different structure to the discoveries
made across episodes.
Candidate quality. At the end of each episode, we score the final candidate with four terms. The
validity term rval is 1 if the structure parses, is charge-balanced, and matches its space group, and
0 otherwise. The novelty term rnov is one minus the structural similarity to the closest Materials Project entry (Jain et al., 2013). The stability term rstab relaxes the candidate and decreases
smoothly from 1 on the hull as Ehull grows, so the agent receives a signal before it finds stable
structures. It is close to 0 for candidates that match a known structure or do not use exactly the
requested elements or formula. For property-conditioned tasks, the property term rprop is 1 when
the predicted band gap meets the target and decreases with the distance to it.
Credit for distinct discoveries. We sample a group of G episodes for each prompt and compare
their final structures with pymatgen’s StructureMatcher (Ong et al., 2013). A candidate qualifies
if it is novel, satisfies the request, and has Ehull ≤ 0.1 eV/atom. When several episodes find the
same qualifying structure, they share the credit for that discovery. For a qualifying candidate i, the
discovery term is
1
rdisc = ,
(2)
ki
where ki is the number of matching structures in its group; candidates that do not qualify receive
zero. For example, four occurrences of one qualifying structure receive 1/4 each, while four different qualifying structures receive one each. Summed over the group, rdisc counts distinct qualifying
structures.
Encouraging further exploration. The diversity term rdiv is a fixed bonus for candidates with
no structural match in their group, even before they are stable, which encourages exploration while
stable discoveries remain rare. We also penalize repeats. Each candidate is identified by its formula
and space group, and we keep a history of the last H submissions scored during training. If the
identifier is shared with another candidate in the group or appears in the history, rstab is multiplied
by 0.05; if it appears in the history, rdisc is set to 0. If Materials Project already has a stable structure
with the same composition, both rstab and rdisc are multiplied by 0.3.
Finally, a submission term rsub encourages an explicit
∑︁ final answer. The reward for episode i is the
weighted sum of the terms described above, Ri = j λj rj , with the weights λj and the exact form
of each term given in Appendix A.1.
5

Under review as a conference paper at ICLR 2027

270
271

4.4

272
273
274
275
276
277

Supervised fine-tuning. We first collect episodes from a teacher model, Gemini 3.1 Pro, using
the same tools and environment, on training prompts disjoint from the evaluation prompts. We keep
only successful episodes. The teacher must submit a structure explicitly, the structure must be valid
and novel, and its stability must be evaluated. For property-conditioned prompts, the structure must
also reach the requested target. Of 2,000 episodes, 1,183 pass these filters, and we cap the most
frequent task so that the final set of 1,123 episodes covers the task types more evenly. More details
can be found in Appendix A.2. The agent is trained to reproduce the teacher’s reasoning and tool
calls using the next-token prediction loss, with the teacher’s reasoning placed in the agent’s own
thinking block. Tool responses provide context but are excluded from the loss. This stage teaches
the agent how to use the tools and carry a search through to a final submission.

278
279
280
281
282
283
284
285
286
287
288
289
290
291
292
293
294
295
296
297
298
299
300
301
302
303
304
305
306
307
308
309
310
311
312
313
314
315
316
317
318
319
320
321
322
323

T RAINING P ROCEDURE

Reinforcement learning. Starting from the fine-tuned model, we sample G episodes for each
prompt and score them using the reward in Section 4.3. Following GRPO (Shao et al., 2024), the
∑︁G
1
advantage of episode i is its reward minus the group mean, Ai = Ri − G
j=1 Rj , without the
division by the group standard deviation, as in Dr. GRPO. Groups in which all episodes receive the
same reward have zero advantage and are skipped. The advantage is assigned to the tokens generated
by the agent in that episode; tool responses are excluded from the loss. We use the default loss of
prime-rl, which differs from Equation 1 in two ways. Following DPPO, it drops a token when
its probability has already moved by more than 0.2 from the policy that generated the episode, in the
direction of the advantage, instead of clipping the ratio, and it keeps the model close to the policy
that generated the episodes, with a small penalty of weight 10−3 , rather than to a reference model.

5

E XPERIMENTAL S ETTING

Training. We train Qwen3.5-4B (Bai et al., 2023) with prime-rl by Prime Intellect (Intellect,
2025). The SFT teacher is Gemini 3.1 Pro, and filtering leaves about 1,100 episodes collected on
training prompts disjoint from the evaluation prompts. We also repeat both stages with SFT episodes
from Gemini 4 Argon in place of Gemini 3.1 Pro (Appendix A.3). RL prompts are 50% elementset, 20% formula, 10% unconditional, and 20% property-conditioned tasks, with G = 16 episodes
per prompt and a history of H = 4,096 submissions. Each episode allows at most T = 10 turns, 8
stability evaluations, and 8 band-gap predictions. Other hyperparameters are listed in Appendix A.3.
Tasks. We evaluate on four tasks with 8 episodes per prompt, sampled at temperature 1.0: 100
prompts (100 × 8 = 800 episodes) for in-domain and out-of-domain, 125 prompts (125 × 8 = 1,000
episodes) in band-gap so that its counts per 1,000 submissions are measured and not extrapolated,
and 10,000 structures on the unconditional task to match PLaID++. Composition-conditioned tasks
come in two versions: in-domain, with compositions from the MP-20 validation split (Xie et al.,
2022), and out-of-domain, with compositions from WBM (Wang et al., 2021), which are not seen
during training. Unconditional prompts leave the composition free. The band-gap task uses the
targets from PLaID++ (Xu et al., 2025). Its prompts ask for a wide (≥ 3 eV), moderate (1–3 eV), or
low (0.1–1 eV) gap.
Evaluation. We relax each submitted structure for up to 500 steps with two MLIPs not used in
training, Orb-v3 (Rhodes et al., 2025) and eSEN (Fu et al., 2025), and compute Ehull against the
Materials Project hull (Jain et al., 2013). We report the S.U.N. rate (Zeni et al., 2025), the fraction
of submissions that are stable, unique, and novel, where a structure that matches another submission
counts only once. A structure is stable only if both MLIPs agree, and we report two thresholds:
Ehull ≤ 0, as in PLaID++, and Ehull < 0.1 eV/atom, the metastable threshold used by the reward.
Novelty is checked against all of Materials Project, except in the unconditional task, which follows
the protocol of PLaID++ with eSEN alone and novelty against the MP-20. For the band-gap task,
we predict the band gap of each structure with the same model as the agent’s tool, a band-gap head
on MatterSim (Yang et al., 2024), and with MEGNet (Chen et al., 2019), which the agent never sees.
Baselines. On the composition-conditioned tasks, we compare the base, SFT, and SFT+RL versions of the same model, which isolates what each training stage contributes, together with two
6

Under review as a conference paper at ICLR 2027

332
333
334
335
336
337
338
339
340
341
342
343
344
345
346
347
348
349
350
351
352
353
354
355
356
357
358
359
360
361
362
363
364
365
366
367
368
369
370
371
372
373
374
375
376
377

6

R ESULTS

6.1

C OMPOSITION -C ONDITIONED G ENERATION : I N -D OMAIN AND O UT- OF -D OMAIN

We start with composition-conditioned tasks, where the prompt gives the elements or the formula
and the agent has to find a stable, novel structure for it. Figure 2 compares the base, SFT, and
SFT+RL versions of Qwen3.5-4B with three frontier models that use the same tools, and Table 6 in
the appendix gives the exact numbers.

12
10

40

In-domain
Out-of-domain

S.U.N. rate (%)

326
327
328
329
330
331

frontier models, Gemini 3.1 Pro and GLM-5.3 Flash, prompted with the same tools and the same
turn budget. Gemini 3.1 Pro is also the SFT teacher, so it indicates what the agent imitates before
RL. The remaining comparison depends on the task. PLaID++ (Xu et al., 2025) writes a structure
in a single pass from a prompt that fixes a space group or a property target, so it applies to the unconditional and band-gap tasks but not to the composition-conditioned ones. For these two tasks we
compare against its published numbers, as percentages over 10,000 samples for the unconditional
task and as counts per 1,000 submissions for the band-gap task.

S.U.N. rate (%)

324
325

8
6
4

30

20

10
2
0

0
Base SFT SFT+RL SFT SFT+RL GLM-5.3 Gemini Gemini
Flash 3.1 Pro 4 Argon
3.1 Pro data
Argon data

Base SFT SFT+RL SFT SFT+RL GLM-5.3 Gemini Gemini
Flash 3.1 Pro 4 Argon
3.1 Pro data
Argon data

Qwen3.5-4B

Qwen3.5-4B

(a) S.U.N. at Ehull ≤ 0

(b) S.U.N. at Ehull < 0.1

Figure 2: S.U.N. rates on composition-conditioned tasks, with in-domain compositions from MP20 and out-of-domain compositions from WBM, under the held-out consensus. Solid bars are indomain and hatched bars out-of-domain, and error bars are bootstrap standard errors over prompts.
SFT and SFT+RL are shown for each source of SFT data, Gemini 3.1 Pro and Gemini 4 Argon
(darker bars). Exact values, with submission rates, are in Table 6.
The base model rarely submits a structure, and after SFT the agent submits almost always but finds
few discoveries. RL nearly doubles the S.U.N. rate at the metastable threshold, from about 11%
to 20%, both in-domain and on the WBM compositions it never saw during training, with smaller
gains at Ehull ≤ 0. Much of this gain comes from a larger search budget, which we examine in
Figure 5. The reward MLIP gives rates close to the held-out consensus (Appendix B), so the agent
is not simply exploiting the model it was trained on. The 4B agent ends up close to Gemini 3.1 Pro,
the model it learned from during SFT. The two are level at the metastable threshold, Gemini is still
ahead at Ehull ≤ 0, and both do better than GLM-5.3 Flash. The newer Gemini 4 Argon is ahead of
every other model, both in-domain and out-of-domain.
We also train the same model on SFT episodes from Gemini 4 Argon instead of Gemini 3.1 Pro.
The better teacher already helps at the SFT stage, where the agent is as good as our SFT+RL agent
trained on Gemini 3.1 Pro data. RL improves it further, to about 25% at the metastable threshold
both in-domain and out-of-domain, although the gain is smaller than before and the agent is still
behind Gemini 4 Argon. In this run the reward also uses Orb-v3 (Appendix A.3), so only eSEN is
held out, and we see the same trend with eSEN alone (Table 7).
7

Under review as a conference paper at ICLR 2027

378
379

6.2

380
381
382
383
384
385

In unconditional tasks the prompt does not fix the composition, so the agent has to choose both the
elements and the structure. We follow the evaluation from Xu et al. (2025). We relax the structures
with eSEN, compute stability against the same Materials Project hull with Ehull ≤ 0, check novelty
against the MP-20 training set, and count each group of matching structures once. Table 1 compares
10,000 structures from our RL agent with the numbers reported in PLaID++ (Xu et al., 2025).

386
387
388
389
390
391

Table 1: Unconditional generation over 10,000 samples, as a percentage of all samples, where our
model leads on stability.

392
393
394
395
396
397
398
399
400
401
402
403
404
405
406
407
408
409
410
411
412
413
414
415
416
417
418
419
420
421
422
423
424
425
426
427
428
429
430
431

U NCONDITIONAL G ENERATION

Validity (%)
Method

Structural

Composition

Stable (%)

S.U.N. (%)

CDVAE (Xie et al., 2022)
DiffCSP (Jiao et al., 2023)
FlowMM (Miller et al., 2024)
FlowLLM (Sriram et al., 2024)
MatterGen-MP (Zeni et al., 2025)
CrystaLLM-70B (Antunes et al., 2024)
ADiT (Joshi et al., 2025)
PLaID++, SFT only (Xu et al., 2025)
PLaID++, DPO (Xu et al., 2025)
PLaID++ (Xu et al., 2025)

100.0
100.0
96.9
99.9
–
99.6
99.7
99.8
98.8
99.8

86.7
83.3
83.2
90.8
–
95.4
92.1
91.2
92.6
97.3

1.6
5.0
4.6
13.9
13.0
5.3
15.4
7.2
15.6
22.3

–
3.3
2.8
4.7
–
–
5.3
3.6
6.3
7.7

Qwen3.5-4B SFT+RL, Gemini 3.1 Pro data (ours)
Qwen3.5-4B SFT+RL, Gemini 4 Argon data (ours)

99.8
99.8

91.1
98.0

32.4
45.9

3.0
5.5

Nearly all of the agent’s structures are structurally valid, and it has a higher stability rate than every
baseline in the table, 32.4% under eSEN, but its S.U.N. rate of 3.0% is below PLaID++ (7.7%) and
its DPO variant (6.3%), while close to DiffCSP and FlowMM. What holds it back is uniqueness.
Its 3,237 stable structures reduce to only 318 distinct ones, because the agent keeps coming back to
the same structures when nothing in the prompt pushes it elsewhere. The agent trained on Gemini
4 Argon data is more stable (45.9%) and repeats itself less, with 560 distinct structures among its
4,587 stable ones. Its S.U.N. rate rises to 5.5%, still below PLaID++. We leave this as a matter to
future work on how to embed open-ended diversity in an agent without specific constraints.
6.3

P ROPERTY- CONDITIONED : BAND - GAP

The band gap decides whether a material behaves as a metal, a semiconductor, or an insulator, and
asking for a range of band gaps is how one looks for materials for uses such as solar cells or highvoltage electronics. This task is harder for the agent than a composition constraint. The band gap
cannot be read off a structure, so the agent has to pick the elements, estimate the gap with a tool,
and try again when the estimate is off. Following PLaID++ (Xu et al., 2025), which we use as a
baseline, Table 2 counts the submissions that are S.U.N. and have a band gap above each threshold.
The agent finds more such materials than PLaID++ at every threshold, and the difference grows with
the threshold, from more than twice as many above 1 eV to more than seven times as many above
3 eV. The counts are about the same with MEGNet. Part of the difference comes from the search,
as our agent can check the band gap up to 8 times per episode while PLaID++ writes each structure
in one pass. Under MEGNet, 33.6% of the submissions fall in the requested range, against about
13% of MP-20 structures. The moderate range is the hardest (13.9%), and in the low range the agent
mostly finds structures that its tool, but not MEGNet, places in the range.
6.4

A PPLICATION : L EAD - FREE PEROVSKITES

As an application, we showcase how the agent can search for lead-free perovskites. Halide perovskites such as CsPbI3 are promising materials for solar cells and LEDs, and their band gap can be
tuned by changing the elements they are made of. The best-performing ones contain lead, which is
toxic, and finding lead-free alternatives with a similar band gap is still an open problem. We prompt
8

Under review as a conference paper at ICLR 2027

Table 2: Band-gap discoveries per 1,000 submissions, counting the structures that are S.U.N. at
Ehull ≤ 0 and have a band gap above each threshold, ± bootstrap standard error over prompts.

451
452
453
454
455
456
457
458
459
460
461
462
463
464
465
466
467
468
469
470
471
472
473
474
475
476
477
478
479
480
481
482
483
484
485

> 1 eV

> 2 eV

> 3 eV

MEGNet
MEGNet

4.0
15.0

1.0
9.0

0.0
3.0

Qwen3.5-4B SFT+RL (ours)

MatterSim
MEGNet

36.0±6.3
35.0±6.1

29.0±5.7
30.0±5.8

23.0±5.2
25.0±5.3

60

20
Ehull ≤ 0
Ehull < 0.1

10

0
2

5

10

20

40

20

0

Max turns

Figure 4: S.U.N. rate against
the turn limit.

100

SFT
SFT+RL (ours)
Gemini 3.1 Pro
Ehull ≤ 0
Ehull < 0.1

80

6

12

24

66%
64%
41%

40
20

>0.1 0.03–0.1 ≤0.03

best Ehull held (eV/atom)

Stability evaluations

Figure 5: S.U.N. rate of the
best of k episodes.

SFT+RL (ours)
SFT
Gemini 3.1 Pro

60

0
3

Figure 6: Submission rate
against the best Ehull found.

the agent for a stable and novel perovskite (formula ABX3 ) that contains no lead and has a band gap
within 0.2 eV of CsPbI3 , CsPbBr3 , or CsPbCl3 , and run 512 episodes for each of the three targets.
Almost all submitted structures (98.6%) are lead-free,
and 24 episodes (1.6%) satisfy every condition, which
gives 7 different materials, one of which, CsMgI3 ,
matches two targets (Table 11 in the appendix). All the
matches for CsPbI3 replace lead with tin or germanium,
the elements researchers have studied most as lead substitutes. To see whether these compositions can actually form perovskites, we use the usual check based on
the tolerance and octahedral factors, which compare the
sizes of the ions. Three of the seven compositions, including both tin compounds, fall in the region where
halide perovskites form, next to the lead compounds,
and CsBaI3 sits on its edge (Figure 3). The other three,
KGeI3 and the two magnesium iodides, have a B cation
too small for the octahedron of iodide atoms and are
unlikely to be perovskites. Self-consistent DFT places
the two new compositions, KGeI3 and RbMgI3 , within
0.1 eV/atom of the hull. More details, the structures,
and an example episode are in Appendix D.

7

0.9
0.8

Octahedral factor μ

446
447
448
449
450

Band gap

PLaID++, no preference tuning
PLaID++, one iteration

SFT+RL (ours)
Gemini 3.1 Pro

30

S.U.N. rate (%)

440
441
442
443
444
445

Model

next turn submits (%)

434
435
436
437
438
439

S.U.N. rate (%)

432
433

Lead reference
Found by the agent

0.7
0.6
0.5

CsBaI3
KSnBr3
RbSnI3

0.4

perovskite
region

CsPbCl3
CsPbBr3
CsPbI3
TlCdCl3
KGeI3

0.3

CsMgI3

RbMgI3

0.8

0.9

1.0

Tolerance factor t

Figure 3: Tolerance factor t and octahedral factor µ of the lead compounds and
of the lead-free materials found by the
agent. The shaded area is where halide
perovskites usually form.

A NALYSIS AND A BLATIONS

Turn limit. We evaluate the agent with Qwen-3.5 4B-SFT+RL and Gemini 3.1 Pro on the outof-domain task with limits of 2, 5, 10, and 20 turns, judging the structures with the reward MLIP
(Figure 4). We see the agent requires multiple turns to start making discoveries. Its S.U.N. rate is
close to zero with 2 turns as it uses 1 turn to submit. Then it grows up to 10 turns, where both reach
the maximum of their discoveries. Gemini does better when the budget is short, which suggests that
the RL agent has adapted its search to the budget it was trained with.
Search budget. After RL, the agent makes about 27 tool calls per episode, against 16 after SFT,
and runs 6.8 stability evaluations instead of 2.8 (Appendix B.2). To see how much of its gain comes
from this larger budget, we give the other models the same number of evaluations by sampling
9

Under review as a conference paper at ICLR 2027

486
487
488
489
490
491
492
493
494
495
496
497
498
499
500
501
502
503
504
505
506
507
508
509
510
511
512
513
514
515
516
517
518
519
520
521
522
523
524
525
526
527
528
529
530
531
532
533
534
535
536
537
538
539

k episodes per prompt and keeping the submission with the lowest Ehull under the reward MLIP
(Figure 5). At the same budget, SFT with this selection matches the RL agent at the metastable
threshold and does better at Ehull ≤ 0. RL thus teaches the agent to do in one episode what SFT
needs several episodes and an external selection step for.
Plain RL. To measure what the reward of Section 4.3 adds, Table 3: Plain RL against our reward
we repeat the RL stage on Gemini 4 Argon data with each (%). Unconditional rows follow the
episode scored on its own, without the diversity term, the protocol of Table 1.
shared credit, the history, or the tool’s notice that a candidate repeats an earlier one (Table 3). On the unconditional
Plain RL Ours
task the plain agent is stable in 80.6% of its samples, but its
8,057 stable structures reduce to only 158 distinct ones, so Unconditional
Stable
80.6
45.9
its S.U.N. rate is 1.5% against 5.5% with our reward. On the
S.U.N.
1.5
5.5
composition-conditioned tasks the difference is smaller. The
two agents are similar at Ehull ≤ 0, and at the metastable In-domain
Submission
78.8
94.1
threshold the plain agent is lower by 3.0 points in-domain
S.U.N.
(≤
0)
4.1
4.4
and 5.6 out-of-domain, as it submits less often and repeats
S.U.N. (< 0.1)
22.9
25.9
structures more.
Out-of-domain
Submission
S.U.N. (≤ 0)
S.U.N. (< 0.1)

78.5
95.6
Reacting to tool feedback. To see how the agent reacts
7.4
7.1
to what its tools return, we look at every turn where it still
19.4
25.0
has evaluations left and check whether it submits on the next
turn, given the best Ehull it has found so far (Figure 6). After
RL, the agent submits in 64% of these turns when it holds a stable candidate and in only 20% when
all its candidates are unstable, a larger difference than after SFT (41% against 12%).

DFT validation. All the results above rely on MLIPs, which are approximations. We therefore
recomputed Ehull with DFT (Quantum ESPRESSO) for structures that the final RL agent submitted
on the in-domain and out-of-domain tasks, leaving out those with f-electron elements, for which
standard DFT is slow to converge and less reliable. Of the 24 structures that both held-out MLIPs
call stable, 23 lie within 0.1 eV/atom of the hull in DFT, against only 2 of the 11 that only the
reward MLIP calls stable. Our reported discoveries are confirmed by DFT, showing the value of
using multiple MLIPs (Appendix C).

8

C ONCLUSION

We built an agent environment for crystal discovery, in which a language model uses computational
tools over several turns, as a materials scientist would. We trained Qwen3.5-4B in this environment,
first with SFT and then RL. After RL, the agent finds almost twice as many stable, unique, and novel
structures, also for compositions it never saw in training, and performs about as well as Gemini 3.1
Pro, the model it learned from. Its discoveries also hold up when checked with other MLIPs and
with DFT. This model can be used as a cheap way to search for candidates with a given composition
or property, as in our search for lead-free perovskites. Without constraints, the agent often returns
to the same structures, which keeps its S.U.N. rate below that of the best generative models, and
making its search more diverse is an important next step. In the long term, we see this work as a step
toward agents that take a plain description of the material a scientist needs and keep working until
they find one that meets every requirement.
AI USE STATEMENT
In this work, we used generative AI tools to generate synthetic data sets (teacher model traces),
implement methods, clean and reformat datasets, and interpret some of the results. We have not
used generative AI tools to help develop conceptual frameworks, formulate claims, or provide the
critical elements of our claims and hypotheses.
Additionally, we used generative AI tools to create and edit software code, draft parts of this paper
and edit it for readability, create and modify scientific figures, and identify and summarize existing
literature. We have reviewed all AI-assisted work. The synthetic training data was generated by
10

Under review as a conference paper at ICLR 2027

540
541
542
543
544
545
546
547
548
549
550
551
552
553
554
555
556
557
558
559
560
561
562
563
564
565
566
567
568
569
570
571
572
573
574
575
576
577
578
579
580
581
582
583
584
585
586
587
588
589
590
591
592
593

Gemini 3.1 Pro in our own environment and filtered as described in Section 4.4; the AI-written code
was reviewed by the authors and exercised in the experiments reported here; every claim we draw
from the evaluations was checked by the authors against the raw evaluation outputs; AI-drafted text
was revised by the authors prior to the submission; and the cited references were referenced and
added manually. We take responsibility for the final content of this work, including text, claims or
artifacts produced with the aid of generative AI.
E THICS STATEMENT
The use of autonomous tools in science has enormous potential to accelerate discovery, for example
of new materials for renewable energy, electronics, or carbon capture. However, making generative
tools publicly available could also make it easier to design dangerous compounds, so researchers
should address these problems and find ways to mitigate these risks. This work does not involve
human subjects or personal data, and all data were used under their licenses and terms of use.
R EPRODUCIBILITY STATEMENT
We aim to make every part of our pipeline reproducible, from the environment to the evaluation.
Section 4.2 describes the environment and its tools, and Section 4.3 and Appendix A.1 define the
reward. Section 4.4, which also describes how the SFT data are collected and filtered, Section 5,
and Appendix A.3 give the training recipe and hyperparameters, and Appendix A.4 lists the prompts
for each task. RL training takes 32 hours on 8 A100 GPUs. The evaluation protocol, including the
MLIPs, relaxation settings, S.U.N. criteria, and number of episodes per task, is in Section 5, standard
errors are bootstrapped over prompts, and the DFT setup is in Appendix C. The full pipeline, including the SFT data collection and filtering code, is provided in the supplementary material, and we
will open-source the code, the curated SFT dataset, the trained models and the generated structures
upon de-anonymization.

R EFERENCES
Nikhil Abhyankar, Saaketh Desai, Chandan Reddy, et al. Llema: Evolutionary search with llms for
multi-objective materials discovery. In International Conference on Learning Representations,
volume 2026, pp. 139415–139442, 2026.
Luis M Antunes, Keith T Butler, and Ricardo Grau-Crespo. Crystal structure generation with autoregressive large language modeling. Nature Communications, 15(1):10570, 2024.
Jinze Bai, Shuai Bai, Yunfei Chu, Zeyu Cui, Kai Dang, Xiaodong Deng, Yang Fan, Wenbin Ge,
Yu Han, Fei Huang, et al. Qwen technical report. arXiv preprint arXiv:2309.16609, 2023.
Emmanuel Bengio, Moksh Jain, Maksym Korablyov, Doina Precup, and Yoshua Bengio. Flow
network based generative models for non-iterative diverse candidate generation. Advances in
neural information processing systems, 34:27381–27394, 2021.
Daniil A Boiko, Robert MacKnight, Ben Kline, and Gabe Gomes. Autonomous chemical research
with large language models. Nature, 624(7992):570–578, 2023.
Chi Chen, Weike Ye, Yunxing Zuo, Chen Zheng, and Shyue Ping Ong. Graph networks as a universal
machine learning framework for molecules and crystals. Chemistry of Materials, 31(9):3564–
3572, 2019.
Manish Chhowalla, Debdeep Jena, and Hua Zhang. Two-dimensional semiconductors for transistors. Nature Reviews Materials, 1(11):16052, 2016.
Yuan Chiang, Elvis Hsieh, Chia-Hong Chou, and Janosh Riebesell. LLaMP: Large language model
made powerful for high-fidelity materials knowledge retrieval. In Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet Peng (eds.), Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 25189–25221, Suzhou,
China, November 2025. Association for Computational Linguistics. ISBN 979-8-89176-3326. doi: 10.18653/v1/2025.emnlp-main.1280. URL https://aclanthology.org/2025.
emnlp-main.1280/.
11

Under review as a conference paper at ICLR 2027

594
595
596
597
598
599
600
601
602
603
604
605
606
607
608
609
610
611
612
613
614
615
616
617
618
619
620
621
622
623
624
625
626
627
628
629
630
631
632
633
634
635
636
637
638
639
640
641
642
643
644
645
646
647

Qianggang Ding, Santiago Miret, and Bang Liu. Matexpert: Decomposing materials discovery by
mimicking human experts. In International Conference on Learning Representations, volume
2025, pp. 50113–50132, 2025.
Xiang Fu, Brandon M Wood, Luis Barroso-Luque, Daniel S. Levine, Meng Gao, Misko Dzamba,
and C. Lawrence Zitnick. Learning smooth and expressive interatomic potentials for physical
property prediction. In Forty-second International Conference on Machine Learning, 2025. URL
https://openreview.net/forum?id=R0PBjxIbgm.
Jingru Gan, Peichen Zhong, Yuanqi Du, Yanqiao Zhu, Chenru Duan, Haorui Wang, Daniel
Schwalbe-Koda, Carla P Gomes, Kristin A Persson, and Wei Wang. Matllmsearch: crystal structure discovery with evolution-guided large language models. arXiv preprint arXiv:2502.20933,
2025.
Easo P George, Dierk Raabe, and Robert O Ritchie. High-entropy alloys. Nature reviews materials,
4(8):515–534, 2019.
Alireza Ghafarollahi and Markus J Buehler. Autonomous inorganic materials discovery via multiagent physics-aware scientific reasoning. arXiv preprint arXiv:2508.02956, 2025.
Martin A Green, Anita Ho-Baillie, and Henry J Snaith. The emergence of perovskite solar cells.
Nature photonics, 8(7):506–514, 2014.
Nate Gruver, Anuroop Sriram, Andrea Madotto, Andrew Gordon Wilson, Larry Zitnick, and
Zachary Ulissi. Fine-tuned language models generate stable inorganic materials as text. In International conference on learning representations, volume 2024, pp. 21671–21690, 2024.
Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu
Zhang, Shirong Ma, Xiao Bi, et al. Deepseek-r1: Incentivizing reasoning capability in llms via
reinforcement learning. arXiv preprint arXiv:2501.12948, 2025.
Theo Hahn, Uri Shmueli, and JC Wilson Arthur. International tables for crystallography, volume 1.
Reidel Dordrecht, 1983.
Prime Intellect.
prime-rl.

prime-rl, 2025.

URL https://github.com/PrimeIntellect-ai/

Anubhav Jain, Shyue Ping Ong, Geoffroy Hautier, Wei Chen, William Davidson Richards, Stephen
Dacek, Shreyas Cholia, Dan Gunter, David Skinner, Gerbrand Ceder, et al. Commentary: The materials project: A materials genome approach to accelerating materials innovation. APL materials,
1(1), 2013.
Rui Jiao, Wenbing Huang, Peijia Lin, Jiaqi Han, Pin Chen, Yutong Lu, and Yang Liu. Crystal
structure prediction by joint equivariant diffusion. Advances in Neural Information Processing
Systems, 36:17464–17497, 2023.
Bowen Jin, Hansi Zeng, Zhenrui Yue, Jinsung Yoon, Sercan Arik, Dong Wang, Hamed Zamani, and
Jiawei Han. Search-r1: Training llms to reason and leverage search engines with reinforcement
learning. arXiv preprint arXiv:2503.09516, 2025.
Chaitanya K Joshi, Xiang Fu, Yi-Lun Liao, Vahe Gharakhanyan, Benjamin Kurt Miller, Anuroop
Sriram, and Zachary W Ulissi. All-atom diffusion transformers: Unified generative modelling of
molecules and materials. arXiv preprint arXiv:2503.03965, 2025.
Nikita Kazeev, Wei Nong, Ignat Romanov, Ruiming Zhu, Andrey E Ustyuzhanin, Shuya Yamazaki,
and Kedar Hippalgaonkar. Wyckoff transformer: Generation of symmetric crystals. In Fortysecond International Conference on Machine Learning, 2025. URL https://openreview.
net/forum?id=eFHfRQRjJo.
Andres M. Bran, Sam Cox, Oliver Schilter, Carlo Baldassari, Andrew D White, and Philippe
Schwaller. Augmenting large language models with chemistry tools. Nature machine intelligence, 6(5):525–535, 2024.
12

Under review as a conference paper at ICLR 2027

648
649
650
651
652
653
654
655
656
657
658
659
660
661
662
663
664
665
666
667
668
669
670
671
672
673
674
675
676
677
678
679
680
681
682
683
684
685
686
687
688
689
690
691
692
693
694
695
696
697
698
699
700
701

Amil Merchant, Simon Batzner, Samuel S Schoenholz, Muratahan Aykol, Gowoon Cheon, and
Ekin Dogus Cubuk. Scaling deep learning for materials discovery. Nature, 624(7990):80–85,
2023.
Benjamin Kurt Miller, Ricky TQ Chen, Anuroop Sriram, and Brandon M Wood. Flowmm: Generating materials with riemannian flow matching. arXiv preprint arXiv:2406.04713, 2024.
Marcus Olivecrona, Thomas Blaschke, Ola Engkvist, and Hongming Chen. Molecular de-novo
design through deep reinforcement learning. Journal of cheminformatics, 9(1):48, 2017.
Shyue Ping Ong, William Davidson Richards, Anubhav Jain, Geoffroy Hautier, Michael Kocher,
Shreyas Cholia, Dan Gunter, Vincent Chevrier, Kristin A. Persson, and Gerbrand Ceder. Python
materials genomics (pymatgen): A robust, open-source python library for materials analysis.
Computational Materials Science, 68:314–319, 2013. doi: 10.1016/j.commatsci.2012.10.028.
Benjamin Rhodes, Sander Vandenhaute, Vaidotas Šimkus, James Gin, Jonathan Godwin, Tim
Duignan, and Mark Neumann. Orb-v3: atomistic simulation at scale. arXiv preprint
arXiv:2504.06231, 2025.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang,
Mingchuan Zhang, YK Li, Yang Wu, et al. Deepseekmath: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300, 2024.
Anuroop Sriram, Benjamin K Miller, Ricky T Chen, and Brandon Wood. Flowllm: Flow matching
for material generation with large language models as base distributions. Advances in Neural
Information Processing Systems, 37:46025–46046, 2024.
Wenhao Sun, Stephen T Dacek, Shyue Ping Ong, Geoffroy Hautier, Anubhav Jain, William D
Richards, Anthony C Gamst, Kristin A Persson, and Gerbrand Ceder. The thermodynamic scale
of inorganic crystalline metastability. Science advances, 2(11):e1600225, 2016.
Izumi Takahara, Teruyasu Mizoguchi, and Bang Liu. Accelerated inorganic materials design with
generative ai agents. Cell Reports Physical Science, 6(12), 2025.
Hai-Chen Wang, Silvana Botti, and Miguel AL Marques. Predicting stable crystalline compounds
using chemical similarity. npj Computational Materials, 7(1):12, 2021.
Tian Xie, Xiang Fu, Octavian-Eugen Ganea, Regina Barzilay, and Tommi S. Jaakkola. Crystal diffusion variational autoencoder for periodic material generation. In International Conference on Learning Representations, 2022. URL https://openreview.net/forum?id=
03RLpj-tc_.
Andy Xu, Rohan Desai, Larry Wang, Ethan Ritz, and Gabriel Hope. Plaid++: A preference aligned
language model for targeted inorganic materials design. arXiv preprint arXiv:2509.07150, 2025.
Han Yang, Chenxi Hu, Yichi Zhou, Xixian Liu, Yu Shi, Jielan Li, Guanzhi Li, Zekun Chen,
Shuizhou Chen, Claudio Zeni, et al. Mattersim: A deep learning atomistic model across elements, temperatures and pressures. arXiv preprint arXiv:2405.04967, 2024.
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R Narasimhan, and Yuan
Cao. React: Synergizing reasoning and acting in language models. In The Eleventh International
Conference on Learning Representations, 2023. URL https://openreview.net/forum?
id=WE_vluYUL-X.
Claudio Zeni, Robert Pinsler, Daniel Zügner, Andrew Fowler, Matthew Horton, Xiang Fu, Zilong
Wang, Aliaksandra Shysheya, Jonathan Crabbé, Shoko Ueda, et al. A generative model for inorganic materials design. Nature, 639(8055):624–632, 2025.
Qing Zhao, Sanjuna Stalin, Chen-Zi Zhao, and Lynden A Archer. Designing solid-state electrolytes
for safe, energy-dense batteries. Nature Reviews Materials, 5(3):229–252, 2020.
Ruiming Zhu, Wei Nong, Shuya Yamazaki, and Kedar Hippalgaonkar. Wycryst: Wyckoff inorganic
crystal generator framework. Matter, 7(10):3469–3488, 2024.

13

Under review as a conference paper at ICLR 2027

702
703

A

M ETHOD D ETAILS

704
705
706
707
708
709

A.1

R EWARD D ETAILS

Table 4 gives the value, range, and weight of each reward term described in Section 4.3.
Table 4: Reward terms and weights. The property term is only active for property-conditioned tasks.

710
711
712
713
714
715

727
728
729
730
731
732
733
734
735
736
737
738
739
740
741
742
743
744
745
746
747
748
749
750
751
752
753
754
755

Value

Range

λj

rval

1 if the structure parses, is charge-balanced, and matches its
space group; 0 otherwise
One minus the structural similarity to the closest Materials
Project entry
s(Ehull ) (Eq. 3) times the novelty factor; ×0 if the constraint
is violated, ×0.05 for repeats in the group or history, ×0.3 for
compositions with a known stable structure
Band gap: 1 inside the requested range, linear to 0 at 1 eV outside it.
1/ki for a qualifying candidate (Eq. 2); 0 for repeats in the history, ×0.3 for compositions with a known stable structure
0.5 if no other candidate in the group matches the structure; 0
otherwise
+1 for an explicit submission, 0 if the best evaluated candidate
is used instead, −0.5 if there is no valid candidate

{0, 1}

1

[0, 1]

0.5

[0, 1]

4

[0, 1]

0.5

[0, 1]

1

{0, 0.5}

1.5

{−0.5, 0, 1}

0.5

rnov
rstab

716
717
718
719
720
721
722
723
724
725
726

Term

rprop
rdisc
rdiv
rsub

Stability score. The stability term rstab starts from a score of the candidate’s energy above the
hull E (in eV/atom),
(︃
)︃
1
E
1
1
s(E) = exp −
+ ·
.
(3)
2
0.05
2 1 + E/0.3
The first term peaks sharply at the hull, and the second decays slowly so that structures far from the
hull still receive a signal(︁ (s = 0.44 at 0.1 eV/atom
and 0.19 at 0.5 eV/atom). This score is multiplied
)︁
by the novelty factor σ (rnov − 0.55)/0.1 , where σ is the logistic function, which is close to 0 for
a match to a known structure and close to 1 otherwise.
A.2

SFT DATA C URATION

Collection. We draw 2,000 prompts from the MP-20 training split and run one episode of Gemini
3.1 Pro on each. Table 5 gives the number of prompts per task. The teacher works in the same
environment as the agent, with at most 10 turns and 8 stability evaluations, and receives the same
tool responses. The feedback in its episodes is therefore the feedback the agent sees during RL. No
prompt comes from the MP-20 validation split or from WBM, which we use for evaluation.
Filtering. We keep an episode only if the submitted structure is valid, receives a nonzero stability
score, has a structural similarity below 0.5 to the closest Materials Project entry, and was submitted explicitly. For property-conditioned prompts, the structure must also fall inside the requested
range. The property condition removes most episodes (566), followed by novelty (210), validity
(32), stability (5), and missing submissions (4), which leaves 1,183 episodes.
Balancing. Element-set prompts make up almost half of the kept episodes, and SFT only needs
to teach the format and the tool loop before RL. We therefore cap element-set episodes at 500 and
keep all the others. Within the capped task, we group episodes by their number of turns and number
of distinct tools used, and sample evenly across the groups so that short and long searches are both
represented. The final set has 1,123 episodes. A median episode has 10 turns, 17 tool calls, and 3
stability evaluations, and every episode fits in the 16,384-token context without truncation.
Gemini 4 Argon data. We repeat the collection with Gemini 4 Argon on 2,000 training prompts
with the same task mix, and apply the same filters and cap, which leaves 1,354 episodes. We remove
16 with malformed tool calls. These episodes are about twice as long as those of Gemini 3.1 Pro, so
14

Under review as a conference paper at ICLR 2027

756
757
758
759
760
761
762
763

we raise the SFT context to 32,768 tokens and drop the 26 episodes that still do not fit. The final set
has 1,312 episodes. Table 5 refers to the Gemini 3.1 Pro data.
Table 5: SFT episodes per task: collected from the teacher, kept after filtering, and used for training.
Task

764
765
766
767
768
769
770
771
772
773
774
775
776
777
778
779
780
781
782
783
784
785
786
787
788
789
790
791
792
793
794
795
796
797
798
799
800
801
802
803
804
805
806
807
808
809

A.3

Collected

Filtered

Used

Element set
Formula
Unconditional
Band gap
Bulk modulus

603
269
158
499
471

560
245
138
212
28

500
245
138
212
28

Total

2,000

1,183

1,123

T RAINING D ETAILS

This section gives the hyperparameters not listed in Section 5.
Supervised fine-tuning.
2 × 10−5 .

We train for three epochs with a batch size of 8 and a learning rate of

Reinforcement learning. Each step uses 8 prompts with G = 16 episodes each, sampled at temperature 1.15 with at most 2,048 generated tokens per model response. The advantage is meancentered and not normalized by the standard deviation. A token is dropped from the loss when its
probability has moved by more than 0.2 from the policy that generated the episode, upwards for a
positive advantage and downwards for a negative one. The penalty that keeps the model close to that
policy is the squared log-ratio of the two probabilities, with weight 10−3 . These are the prime-rl
defaults, and they keep the updates stable when episodes come from a slightly older policy. All other
loss settings follow the prime-rl defaults.
Training on Gemini 4 Argon data. SFT uses the same recipe on the Gemini 4 Argon episodes
(Appendix A.2). RL runs for 300 steps instead of 200, with a context of 40,960 tokens and at most
4,096 generated tokens per response, because these episodes are longer. The reward changes in two
ways. The discovery credit rdisc is halved for structures between 0 and 0.1 eV/atom above the hull,
and the stability term takes the worse of the hull energies given by the reward MLIP and by Orb-v3
on the relaxed structure. Orb-v3 is therefore not held out for this model, and eSEN is. The stability
tool that the agent calls is unchanged.
A.4

TASK P ROMPTS

Each task fills a fixed template. The boxes below show one example prompt per task.
Element set
Propose a thermodynamically stable inorganic crystal structure composed
only of the elements: Li, Mn, O. Maximum 20 atoms per primitive cell.
Formula
Propose a thermodynamically stable inorganic crystal structure with the
formula LiMnO2.
Unconditional
Propose a thermodynamically stable, novel inorganic crystal structure.
Maximum 20 atoms per primitive cell.
Band gap
Propose a thermodynamically stable inorganic crystal structure with
a moderate electronic band gap between 1.0 and 3.0 eV (PBE scale).
Maximum 20 atoms per primitive cell.

15

Under review as a conference paper at ICLR 2027

810
811

B

C OMPOSITION -C ONDITIONED R ESULTS

812
813
814
815
816
817

B.1

A DDITIONAL TABLES

818
819
820
821
822
823

Table 6 gives the submission and S.U.N. rates plotted in Figure 2. In all the tables, the SFT and
SFT+RL rows of Qwen3.5-4B are grouped by the model that produced their SFT data, Gemini 3.1
Pro or Gemini 4 Argon.
Table 6: Submission and S.U.N. rates (%) on composition-conditioned tasks, with in-domain (ID)
compositions from MP-20 and out-of-domain (OOD) compositions from WBM. Subscripts are bootstrap standard errors over prompts.
S.U.N. (≤ 0)

Submission
ID

OOD

ID

OOD

ID

OOD

824
825
826
827
828

GLM-5.3 Flash
Gemini 3.1 Pro
Gemini 4 Argon

98.4±0.6
99.2±0.3
99.4±0.3

99.5±0.4
99.8±0.2
99.0±0.5

1.1±0.3
4.1±0.8
8.5±1.5

2.0±0.6
6.0±1.0
10.2±1.4

11.2±1.2
21.2±1.5
37.5±2.3

10.2±1.2
20.6±1.6
30.4±1.9

Qwen3.5-4B
Base

32.6±1.8

31.1±1.7

0.0±0.0

0.1±0.1

1.6±0.5

1.2±0.4

829
830
831
832
833
834

Qwen3.5-4B, Gemini 3.1 Pro data
SFT
94.0±0.9 95.2±0.7
SFT+RL
99.4±0.3 99.8±0.2

2.0±0.5
2.8±0.6

3.6±0.7
5.4±1.1

11.4±1.2
20.5±1.9

11.5±1.4
20.1±2.0

Qwen3.5-4B, Gemini 4 Argon data
SFT
89.8±1.1 90.5±1.2
SFT+RL
94.1±1.1 95.6±0.8

4.1±0.9
4.4±1.0

6.1±1.3
7.1±1.3

23.5±2.2
25.9±2.2

20.5±2.1
25.0±2.3

835
836
837
838
839
840
841
842
843
844
845
846

Model

S.U.N. (< 0.1)

Table 7 reports S.U.N. rates for each MLIP separately, over 800 episodes per task. EquFlashV2 is
the reward MLIP and is shown for reference only; the consensus counts a structure as stable only if
both held-out MLIPs, Orb-v3 and eSEN, agree. Tables 8 and 9 break these results down into counts,
in-domain and out-of-domain. At Ehull ≤ 0, each column keeps the structures from the previous
one that are also unique, and then novel. Converged is the percentage of relaxations that reach
fmax = 0.02 eV/Å within 500 steps. In these tables, the best result for each MLIP is in bold. For
the SFT+RL agent trained on Gemini 4 Argon data, Orb-v3 is part of the reward (Appendix A.3), so
only its eSEN rows are held out.

847
848
849
850
851
852
853
854
855
856
857
858
859
860
861
862
863

16

Under review as a conference paper at ICLR 2027

864
865
866
867
868
869
870
871
872
873
874
875
876
877
878
879
880
881
882
883
884
885
886
887
888
889
890
891
892
893
894
895
896
897
898
899
900
901
902
903
904
905
906
907
908
909
910
911

Table 7: S.U.N. rates (%) per MLIP on in-domain (ID) and out-of-domain (OOD) compositionconditioned tasks.

Model
GLM-5.3 Flash

Gemini 3.1 Pro

Gemini 4 Argon

S.U.N. (≤ 0)

S.U.N. (< 0.1)

MLIP

ID

OOD

ID

OOD

EquFlashV2 (reward)
Orb-v3
eSEN

2.2
2.0
1.8

2.2
3.2
3.1

12.5
16.5
14.2

11.5
16.4
13.0

Consensus

1.1

2.0

11.2

10.2

EquFlashV2 (reward)
Orb-v3
eSEN

3.9
4.8
4.8

6.4
6.9
7.0

22.2
25.6
23.5

22.1
22.4
22.9

Consensus

4.1

6.0

21.2

20.6

EquFlashV2 (reward)
Orb-v3
eSEN

8.8
9.6
9.1

11.2
11.4
11.5

38.1
39.8
38.6

31.1
31.4
31.4

Consensus

8.5

10.2

37.5

30.4

EquFlashV2 (reward)
Orb-v3
eSEN

0.4
0.8
0.6

0.8
0.4
0.2

1.6
4.2
2.9

2.4
3.1
1.9

Consensus

0.0

0.1

1.6

1.2

3.4
3.0
3.0

3.9
4.1
4.2

14.6
18.2
15.4

13.4
16.6
14.2

Consensus

2.0

3.6

11.4

11.5

EquFlashV2 (reward)
Orb-v3
eSEN

4.4
3.5
3.9

6.0
6.5
6.9

21.8
25.8
24.4

20.4
23.5
23.0

Consensus

2.8

5.4

20.5

20.1

5.2
4.8
4.9

6.5
7.2
7.1

24.5
28.8
27.1

21.5
24.4
23.9

Consensus

4.1

6.1

23.5

20.5

EquFlashV2 (reward)
Orb-v3
eSEN

4.2
5.4
5.1

6.8
7.9
8.1

26.4
30.8
29.5

25.2
28.5
27.9

Consensus

4.4

7.1

25.9

25.0

Qwen3.5-4B
Base

Qwen3.5-4B, Gemini 3.1 Pro data
EquFlashV2 (reward)
Orb-v3
SFT
eSEN

SFT+RL

Qwen3.5-4B, Gemini 4 Argon data
EquFlashV2 (reward)
Orb-v3
SFT
eSEN

SFT+RL

912
913
914
915
916
917

17

Under review as a conference paper at ICLR 2027

918
919
920
921
922
923
924
925
926
927
928
929
930
931
932
933
934
935
936
937
938
939
940
941
942
943
944
945
946
947
948
949
950
951
952
953
954
955
956
957
958
959
960
961
962
963
964
965

Table 8: Breakdown of discoveries per MLIP on the in-domain composition-conditioned task
(counts out of 800 episodes).
Ehull ≤ 0
Model

MLIP

GLM-5.3 Flash

Ehull < 0.1

Stable

Unique

Novel

Stable

S.U.N.

Converged

EquFlashV2 (reward)
Orb-v3
eSEN

28
27
29

20
20
21

18
16
14

198
252
244

100
132
114

97
98
77

Gemini 3.1 Pro

EquFlashV2 (reward)
Orb-v3
eSEN

81
97
103

34
41
42

31
38
38

446
492
487

178
205
188

100
100
91

Gemini 4 Argon

EquFlashV2 (reward)
Orb-v3
eSEN

209
215
208

76
83
77

70
77
73

679
691
689

305
318
309

100
100
96

EquFlashV2 (reward)
Orb-v3
eSEN

5
9
13

3
7
8

3
6
5

18
40
39

13
34
23

97
98
67

Qwen3.5-4B, Gemini 3.1 Pro data
EquFlashV2 (reward)
SFT
Orb-v3
eSEN

42
40
45

29
27
29

27
24
24

186
237
220

117
146
123

97
98
75

EquFlashV2 (reward)
Orb-v3
eSEN

65
55
67

38
30
34

35
28
31

278
337
333

174
206
195

98
99
81

Qwen3.5-4B, Gemini 4 Argon data
EquFlashV2 (reward)
SFT
Orb-v3
eSEN

62
63
64

47
45
46

42
38
39

294
344
337

196
230
217

98
97
77

EquFlashV2 (reward)
Orb-v3
eSEN

64
72
86

39
47
47

34
43
41

320
363
372

211
246
236

99
99
90

Qwen3.5-4B
Base

SFT+RL

SFT+RL

966
967
968
969
970
971

18

Under review as a conference paper at ICLR 2027

972
973
974
975
976
977
978
979
980
981
982
983
984
985
986
987
988
989
990
991
992
993
994
995
996
997
998
999
1000
1001
1002
1003
1004
1005
1006
1007
1008
1009
1010
1011
1012
1013
1014
1015
1016
1017
1018
1019

Table 9: Breakdown of discoveries per MLIP on the out-of-domain composition-conditioned task
(counts out of 800 episodes).
Ehull ≤ 0
Model

MLIP

GLM-5.3 Flash

Ehull < 0.1

Stable

Unique

Novel

Stable

S.U.N.

Converged

EquFlashV2 (reward)
Orb-v3
eSEN

27
37
35

20
28
26

18
26
25

157
200
194

92
131
104

99
99
86

Gemini 3.1 Pro

EquFlashV2 (reward)
Orb-v3
eSEN

133
148
146

55
58
58

51
55
56

419
427
436

177
179
183

100
100
97

Gemini 4 Argon

EquFlashV2 (reward)
Orb-v3
eSEN

282
286
286

92
91
93

90
91
92

626
624
635

249
251
251

100
100
99

EquFlashV2 (reward)
Orb-v3
eSEN

6
3
3

6
3
3

6
3
2

23
32
26

19
25
15

97
97
65

Qwen3.5-4B, Gemini 3.1 Pro data
EquFlashV2 (reward)
SFT
Orb-v3
eSEN

60
64
61

34
35
34

31
33
34

163
199
187

107
133
114

99
99
81

EquFlashV2 (reward)
Orb-v3
eSEN

76
89
91

49
53
56

48
52
55

259
290
296

163
188
184

99
99
88

Qwen3.5-4B, Gemini 4 Argon data
EquFlashV2 (reward)
SFT
Orb-v3
eSEN

91
102
96

59
63
60

52
58
57

250
282
289

172
195
191

99
99
85

EquFlashV2 (reward)
Orb-v3
eSEN

100
108
108

59
68
68

54
63
65

295
323
330

202
228
223

100
100
92

Qwen3.5-4B
Base

SFT+RL

SFT+RL

1020
1021
1022
1023
1024
1025

19

Under review as a conference paper at ICLR 2027

1026
1027

B.2

1028
1029
1030
1031
1032
1033

Figure 7 shows how many times each model calls each tool per episode on the out-of-domain task.

propose_
structure
evaluate_
structure
check_
novelty
retrieve_
materials

1034
1035
1036
1037
1038
1039

Base
SFT
SFT+RL (ours)

submit

1040
1041
1042
1043
1044
1045
1046
1047
1048
1049
1050

T OOL U SAGE

0

3

6

9

tool calls per episode
Figure 7: Tool calls per episode, by tool and model, on the out-of-domain task.
B.3

E XAMPLE T RAJECTORY

Figure 8 shows one complete episode of the RL agent on an in-domain composition-conditioned
prompt.

1051
1052
1053
1054
1055
1056
1057
1058
1059
1060
1061
1062
1063
1064
1065
1066
1067
1068
1069
1070
1071
1072
1073
1074
1075
1076
1077
1078
1079

20

Under review as a conference paper at ICLR 2027

1080
1081
1082
1083
1084
1085
1086
1087
1088
1089
1090
1091
1092
1093
1094
1095
1096
1097
1098
1099
1100
1101
1102
1103
1104
1105
1106
1107
1108
1109
1110
1111
1112
1113
1114
1115
1116
1117
1118
1119
1120
1121
1122
1123
1124
1125
1126
1127
1128
1129
1130
1131
1132
1133

Figure 8: Multi-turn trajectory of the Qwen3.5-4B SFT+RL agent on an in-domain prompt with
target composition SrTlHg2 . Each row is one turn, labelled with the tool calls made in that turn;
the crystals in a row are the candidates created there, annotated with the energy above hull returned
by the in-episode MLIP. The submitted structure is shown again as the result in the turn in which it
was submitted. Blue frames and arrows mark the submitted candidate: proposed as SrHg3 (Pm-3m)
at turn 2, edited by substituting site 3 to Tl at turn 5, re-scored at turn 7 and submitted at turn 8.
Renders: OVITO, with cation coordination polyhedra.

21

Under review as a conference paper at ICLR 2027

1134
1135
1136
1137
1138
1139
1140
1141
1142
1143
1144
1145
1146
1147
1148
1149
1150
1151
1152
1153
1154
1155
1156
1157
1158
1159
1160
1161
1162
1163
1164
1165
1166
1167
1168
1169
1170
1171
1172
1173
1174
1175
1176
1177
1178
1179
1180
1181
1182
1183
1184
1185
1186
1187

C

DFT VALIDATION

Table 10 lists the structures from the final RL agent that we checked with DFT, from the in-domain
and out-of-domain tasks and without f-electron elements. We relax each structure with Quantum
ESPRESSO and compute its energy above the hull from its DFT energy, the DFT energies of the
elements, and the Materials Project hull. Since this overestimates Ehull for halides and sulfides,
for CdI2 and CrAgS2 we also compute the competing phases with DFT. On 16 known materials, 9
on the hull and 7 above it, this setup classifies all of them correctly. Of the 24 structures that both
held-out MLIPs call stable, 23 lie within 0.1 eV/atom of the hull, while only 2 of the 11 that only
the reward MLIP calls stable do.

Table 10: DFT check of structures from the final RL agent. MLIP columns give Ehull (eV/atom)
after relaxation, with the held-out value being the larger of Orb-v3 and eSEN. ≤ marks an upper
bound from a relaxation that did not finish, and failed means that DFT did not converge. † Oxide,
for which our faster DFT setup overestimates Ehull . ‡ From a self-consistent calculation that also
computes the competing phases with DFT.
Task

Formula

Reward MLIP

Held-out MLIP

DFT

Verdict

Stable under both held-out MLIPs (23 of 24 within 0.1 eV/atom)
ID
CdI2
−0.022
−0.018
≤ 0‡
ID
CrAgS2
−0.004
−0.004
≤ 0‡
ID
Rb3 AgF6
−0.043
−0.047
≤ 0.256
ID
ScIr2
−0.026
−0.019
≤ −0.021
ID
SrTlHg
0.001
−0.000
≤0
ID
TaGeIr
0.076
−0.083
≤0
ID
Ti2 Ru
−0.013
−0.009
≤0
ID
ZrNiPb
−0.064
−0.071
≤0
OOD Ba(SnRh)2
−0.095
−0.092
≤ −0.108
OOD BaSnRh
−0.082
−0.089
≤ −0.103
OOD CaWN2
−0.282
−0.285
≤0
OOD CaWN2
−0.099
−0.103
0.012
OOD CaWN2
−0.091
−0.091
0.037
OOD CsInBi
−0.015
−0.013
≤0
OOD NbVGe
−0.034
−0.032
≤0
OOD Sc2 Al3 Ir
−0.076
−0.072
≤0
OOD ScAlIr
−0.008
−0.016
≤0
OOD ScIr2
−0.026
−0.019
≤0
OOD Sr(SiNi)2
−0.040
−0.036
≤0
OOD Y(PIr)2
−0.064
−0.048
≤0
OOD YPIr
−0.017
−0.026
≤0
OOD YPIr
0.003
−0.002
≤0
OOD ZrAsRh
−0.064
−0.098
≤0
OOD ZrSbIr
−0.145
−0.200
≤0

within 0.1
within 0.1
not finished
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1
within 0.1

Stable under the reward MLIP only (2 of 11 within 0.1 eV/atom)
ID
CaMn(Ir4 O5 )2
−526
14
–
ID
Li2 GaPd2
−11
0.991
–
ID
Li2 GaPd3
−8.600
12
0.385
ID
Li2 TiZnO4
−0.164
1.636
–
ID
Li2 TiZnO5
−4.205
0.406
–
ID
Li6 Ga6 Pd
−329
13
–
ID
LiSb2 O7
−0.305
0.812
1.453
ID
LiTiO3
−3.576
11
0.938
ID
LiZn2
−0.003
0.003
≤0
OOD ScGeIr
−0.001
0.008
0.011
OOD Ti2 Rh2 Se
−700
14
–

failed
failed
above
failed
failed
failed
above†
above†
within 0.1
within 0.1
failed

22

Under review as a conference paper at ICLR 2027

1188
1189

D

1190
1191
1192
1193
1194
1195

Setup. We use three lead compounds as references, CsPbI3 (1.50 eV), CsPbBr3 (2.16 eV), and
CsPbCl3 (2.28 eV). We predict their band gaps from their Materials Project structures with the same
model the agent uses as a tool, so any systematic error of the model affects the target and the candidates in the same way. An episode counts as a success if the submitted structure contains no lead, has
ABX3 stoichiometry, has a band gap within 0.2 eV of the reference, is stable (Ehull < 0.1 eV/atom
under the reward MLIP), and is novel (similarity below 0.9 to the closest known structure). We
run the Qwen3.5-4B SFT+RL agent for 512 episodes per reference, with 10 turns and 6 stability
evaluations per episode.

1196
1197
1198
1199
1200
1201
1202
1203
1204
1205
1206
1207
1208
1209
1210
1211
1212
1213
1214
1215
1216
1217
1218

L EAD - FREE P EROVSKITES

Results. Out of 1,536 episodes, 99.7% end with a submitted structure, 98.6% with one that contains no lead, and 87.8% with one that is also ABX3 . About 30% are also stable and novel, but only
24 (1.6%) also have the right band gap, so the band gap is by far the hardest condition. The success rate stays about the same as we run more episodes, but the agent keeps finding new materials,
with 2 distinct ones after 128 episodes per reference, 7 after 256, and 8 after 512. Table 11 lists
them, Figure 10 shows how the band gaps of all lead-free submissions spread around the targets,
and Figure 9 compares one of them with its lead reference. For the tolerance and octahedral factors
in Figure 3 we use Shannon radii, with 12-fold coordination for the A site and 6-fold for the B site
and the halide. Sn2+ has no Shannon radius, so we use 1.10 Å. With 1.18 Å instead, RbSnI3 stays
in the perovskite region and KSnBr3 moves to its edge (t = 0.81). All of them are cubic perovskites
(P m3̄m). Only KGeI3 and RbMgI3 are new compositions, and a self-consistent DFT calculation
places both within 0.1 eV/atom of the hull (0.080 and 0.075 eV/atom). The other five are already in
Materials Project with lower-energy structures that are not cubic, so for these the agent found new
cubic polymorphs rather than new compounds. TlCdCl3 contains no lead, but it contains thallium,
which is also toxic. Figure 11 shows one of the episodes that found KSnBr3 . The agent proposes
several Sn and Ge variants at once, drops the three that the novelty check reports as known, checks
the band gap of the one left, and tries a few backups before submitting it.
KSnBr3
found by the agent
1.41 eV

CsPbI3
lead reference
1.50 eV

1219
1220
1221
1222
1223
1224
1225
1226
1227
1228
1229
1230
1231
1232
1233
1234
1235

Cs

Pb

I

K

Sn

Br

Figure 9: CsPbI3 and KSnBr3 , one of the materials found by the agent, have the same cubic perovskite structure, with the metal (Pb or Sn) at the center of an octahedron of halide atoms. Band
gaps are predicted by the band-gap model.

1236
1237
1238
1239
1240
1241

23

Under review as a conference paper at ICLR 2027

1242
1243
1244
1245
1246
1247
1248
1249
1250
1251
1252
1253
1254
1255
1256
1257
1258
1259
1260
1261
1262
1263
1264
1265
1266
1267
1268
1269
1270
1271
1272
1273
1274
1275
1276
1277
1278
1279
1280
1281
1282
1283
1284
1285
1286
1287
1288
1289
1290
1291
1292
1293
1294
1295

unstable

stable

success

CsPbI3
1.50 eV
CsPbBr3
2.16 eV
CsPbCl3
2.28 eV
0

1

2

3

4

5

6

7

Predicted band gap (eV)

Figure 10: Predicted band gaps of the lead-free ABX3 submissions, one row per lead compound,
with its band gap (line) and the ±0.2 eV target (shaded). Each dot is one episode, colored as
unstable (Ehull ≥ 0.1 eV/atom), stable, or a full success (stable, novel, and in the target). Only the
798 episodes where the agent predicted the band gap of its submission are shown.

Table 11: Lead-free perovskites found by the agent. Band gap and Ehull are medians over the
successful episodes, and all structures are cubic (P m3̄m). The last column gives the lowest-energy
Materials Project phase of the same composition, if any.
Reference

Material

Episodes

Band gap (eV)

Ehull (eV/atom)

MP phase

CsPbI3 (1.50 eV)

KSnBr3
KGeI3
RbSnI3

4
2
1

1.41
1.44
1.60

0.071
0.092
0.077

P nma
–
P nma

CsPbBr3 (2.16 eV)

CsMgI3

2

2.33

0.076

P 63 /mmc

CsPbCl3 (2.28 eV)

CsMgI3
RbMgI3
CsBaI3
TlCdCl3

8
3
3
1

2.39
2.26
2.43
2.47

0.066
0.073
0.074
0.053

P 63 /mmc
–
P nma
P nma

Episode for CsPbI3 (target 1.50 eV)
1 retrieve materials: Rb-Sn-I, Rb-Sn-Br, Cs-Ge-I, Cs-Sn-Br
2 propose structure (Pm-3m): CsSnCl3, RbSnCl3, RbGeI3, KSnBr3
3 check novelty: only KSnBr3 is novel
4 evaluate structure(KSnBr3): E hull = 0.067 eV/atom
predict band gap(KSnBr3): 1.42 eV
propose structure: CsCaI3, KCaI3, RbCaI3, CsSrI3 (backups)
5--6 screen backups: known, E hull 0.12--0.20 eV/atom, or gap 3.06 eV
7 submit(KSnBr3)

Figure 11: One successful episode for the CsPbI3 target, with one line per turn and shortened tool
outputs.

24

