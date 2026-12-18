# Historical Compass — Design

Concept (Michael, 2026-12-17): a compass-type app where a quiz determines your
political leanings, then compares you to the historical figures you match up
with — closest matching **ideology** and closest matching **historical figure**,
with the reasons why.

## Results structure

Not a single match. The result leads with:

- **Your ideology** — the closest ideology label for the user's answer profile.
- **Your closest historical match** — the nearest figure overall (top 3 shown).
- **Category winners** — best match per category; they can be different people.
- **Why** — for every match: match %, strongest shared positions (the actual
  quiz statements where user and figure align), and one notable difference
  ("where you split"). No match is shown without its reasons.

Categories (overall weights the five equally):

1. Economics — markets vs state control, property, taxation, welfare, labour, trade
2. Social & Rights — civil liberties, equality, free expression, religion, tradition, punishment
3. Environment & Land — conservation, public lands, industrial growth, local control of resources
4. Government & Authority — democracy vs strongman rule, centralisation, rule of law, state power
5. World & Nation — nationalism vs cooperation, war, alliances, borders, empire

Test lengths (Michael, 2026-12-17): three tests from one cumulative bank —
30 questions (the core set: Economics 6, Social 6, Environment 5, Government 6,
World 7) · 60 (core + Block B, exactly 12 per category) · 120 (core + Blocks B
and C, exactly 24 per category). Longer tests include the shorter ones and
separate close matches more sharply. All 27 figures are scored on all 120
questions (core in `score_matrix.py`, extensions in `ext_scores_1/2/3.py`,
questions in `questions_extended.py`).

## The 30 questions (standard quiz)

Statements, answered Strongly Agree / Agree / Neutral / Disagree / Strongly
Disagree. Wording kept timeless so figures from any era can be scored against
the same statements.

**Economics**
1. The government should guarantee basic necessities (food, housing, healthcare) for everyone, even if that means high taxes.
2. Private property and free markets create more prosperity than government planning does.
3. Large businesses and monopolies must be broken up or tightly controlled by the state.
4. Workers should have strong unions and a real say in how businesses are run.
5. Wealth should be redistributed so that no one becomes extremely rich while others live in poverty.
6. The government should own or control key industries such as railways, energy, and natural resources.

**Social & Rights**
7. People should be free to say, publish, and believe what they want, even when it offends others or criticises the government.
8. All adults should have equal rights under the law regardless of race, sex, religion, or background.
9. Traditional customs and religious values should guide how society is run.
10. Harsh punishment is necessary to keep order and deter crime.
11. A person's private life and personal choices are their own business, not the state's or the church's.
12. Society works best when people respect established hierarchy and know their place in it.

**Environment & Land**
13. Protecting land, forests, water, and wildlife matters even when it slows business or development.
14. The government should set aside large areas of land as protected parks and reserves.
15. Industrial growth and jobs are more important than environmental damage.
16. Local communities should control the land and resources around them, rather than distant companies or central governments.
17. Land and natural resources exist mainly to be used for human benefit and national strength.

**Government & Authority**
18. In a crisis, a strong leader should be able to act without waiting for courts, legislatures, or voters.
19. Free elections and the rule of law matter more than getting results quickly.
20. Power should be spread among regions and local governments rather than concentrated in one central authority.
21. The state should be able to watch or restrict people it considers dangerous, even before they have committed a crime.
22. Ordinary people can be trusted to govern themselves through democracy.
23. A disciplined, unified state is stronger than one divided by parties, argument, and dissent.

**World & Nation**
24. My country should put its own interests first, even at the expense of other nations.
25. International cooperation and alliances make a country safer and stronger.
26. War is sometimes justified to defend or advance a nation's interests.
27. A country should avoid foreign wars and entanglements whenever possible.
28. Free trade between nations benefits everyone and should be encouraged.
29. Immigrants and newcomers strengthen a country and should be welcomed.
30. A powerful nation has the right to rule other peoples for their own good.

## Roster v1 (27 figures)

Scored in `figure_scores.csv` / `score_matrix.py` from their documented record
(−2 strongly disagree … +2 strongly agree, per question).

Far left: Karl Marx · Vladimir Lenin · Joseph Stalin · Mao Zedong ·
Fidel Castro · Hugo Chávez
Authoritarian / nationalist: Adolf Hitler · Benito Mussolini ·
Napoleon Bonaparte · Otto von Bismarck · Mustafa Kemal Atatürk ·
Lee Kuan Yew · Deng Xiaoping
Democratic left: Clement Attlee · Franklin D. Roosevelt · Indira Gandhi ·
Nelson Mandela · Pierre Trudeau
Democratic centre/right: Abraham Lincoln · Theodore Roosevelt ·
Winston Churchill · John A. Macdonald · Margaret Thatcher · Ronald Reagan
Liberty end: Thomas Jefferson · Mahatma Gandhi · Martin Luther King Jr.

Scoring caveat: figures before modern environmentalism are scored on their
record (conservation, land policy, industrialisation, public health), and those
matches are lower-confidence by nature. Documented record first; inference
labelled.

## Sanity tests (score_matrix.py, 2026-12-17)

Five sample answer profiles run against the matrix; overall winners:

- Free-market conservative → Thatcher 91% (Reagan 90, Churchill 87)
- Democratic socialist → Martin Luther King Jr. 93% (Mandela 90, Gandhi 81)
- Authoritarian nationalist → Mussolini 98% (Hitler 92, Napoleon 89)
- Libertarian-leaning → Jefferson 88% (Mandela 76, Gandhi 73)
- Green communitarian → Gandhi 91% (MLK 86, Mandela 85)

Category winners vary by profile as designed (e.g. the democratic-socialist
profile takes Economics with MLK, Social with Mandela, Environment with FDR).

## Roadmap (Michael, 2026-12-17)

1. Get the focused roster + matching working correctly first.
2. Then expand in **bounded, named sets** (e.g. a "US Presidents" set), one
   fully-scored set at a time — never an open-ended flood of figures.
3. A later phase adds **modern/current figures** as a curated shortlist only:
   there are too many political figures to include everyone, so selection stays
   small and deliberate, each scored against all 30 questions.
