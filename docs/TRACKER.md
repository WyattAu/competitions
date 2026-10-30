# Competition Tracker — joined + targets

> Built 2026-10-30 for WyattAu (chess engine: `latent-oracle`, C++ searchless neural; general stack: Rust/C++/Go/Python).
> Status legend: `[ ]` not joined · `[x]` joined · `[~]` active/ranked.
> Verified live as of scrape date: TCEC S29 running, CEGT lists updating, CodeCup 2027 test round Oct 31 2026, AHC running monthly on AtCoder, Battlesnake arena active, ICFP 2026 completed (next July), NeurIPS 2026 track = 16 comps.

---

## Part A — Chess engine circuit (new, highest priority for latent-oracle)

| # | Challenge | Link | What | Identity | Cadence |
|---|---|---|---|---|---|
| A1 | **TCEC** (Top Chess Engine Championship) | https://tcec-chess.com · rules: https://wiki.chessdom.org/Rules | The premier EvE event; Season 29 live now. Ladder: Qualification → lower leagues → Premier. Engines in active dev preferred; multicore UCI required. Submission deadline = end of current event | Engine name/handle OK | Seasons year-round + Cups |
| A2 | **CEGT** | http://www.cegt.net | Chess Engines Grand Tournament rating lists (40/40, 40/20, blitz); 2.2M+ games; new-engine submissions via the CEGT team | Engine name OK | Lists updated continuously (last: Aug/Oct 2026) |
| A3 | **CCRL** | https://www.computerchess.org.uk/ccrl/ | (already on your list #27 — the action item) Submit compiled UCI engine + settings via TalkChess (https://talkchess.com) → testers run it on 40/15, 40/4, bullet lists | Engine name OK | Continuous |
| A4 | **IPON** | https://iponchess.blogspot.com | Long-running Hungarian amateur-engine rating list; friendly to new/hobby engines | Engine name OK | Continuous |
| A5 | **Lichess Bots** | https://lichess.org/api#tag/Bots · bridge: https://github.com/lichess-bot-devs/lichess-bot | Register a bot account, run your engine 24/7 in rated games vs humans + engines. Per-time-control ladders (bullet→classical) + per-variant ladders. A searchless 0-ply engine is ideal for bullet (trivially meets move-time limits) | Handle | 24/7 rolling |
| A6 | **ICGA WCCC** (World Computer Chess Championship) | https://icga.org | The classic world championship; CG 2026 was held on-site in Maastricht (June 2026), watch for the next WCCC call | Real team attribution | Event-based |
| A7 | **Fishtest** | https://tests.stockfishchess.org/tests | Contribute CPU → earn testing credit → SPRT-test your own chess ideas against Stockfish. Best free strength-feedback loop in existence | Handle | Continuous |
| A8 | **OpenBench** | https://github.com/AndyGrant/OpenBench | Open-source distributed testing network (Fishtest for everyone); spin up testers, test latent-oracle patch batches vs a base | Handle | Continuous |
| A9 | ~~Chess.com Computer Chess Championship~~ | (dead) | Last ran 2018–19; ignore | — | Dormant |

---

## Part B — New: game-AI bot competitions (handle-based)

| # | Challenge | Link | What | Identity | Cadence |
|---|---|---|---|---|---|
| B1 | **Battlesnake** | https://play.battlesnake.com · arena: https://arena.battlesnake.com | Multiplayer snake AI over HTTP (any language); global arena + official tournaments (Standard ran Oct 2026) + community events | Handle | Year-round arena + annual championship |
| B2 | **CodeCup** | https://www.codecup.nl | Dutch Olympiad's game-AI contest since 2002; new board game each year; **next test round Oct 31, 2026** | Handle | Annual (fall–spring season) |
| B3 | **ICFP Programming Contest** | https://icfpcontest2026.com | Legendary 72h open team contest (2026: 29th edition, July 24–27). Pure C++/Rust optimization territory | Handle/team name | Annual, July |
| B4 | **AtCoder Heuristic Contest** | https://atcoder.jp/contests/ (filter: heuristic) | Long-format heuristic optimization (4h sprints + ~10-day marathons); **AHC074 ran Oct 30, 2026**; Rust/C++ dominance. Feeds the World Tour Finals | Handle | ~Monthly |
| B5 | **Universal Cup** | https://qoj.ac | Weekly ICPC-style team contest, open to all, persistent team rating | Handle/team | Weekly |
| B6 | **Open Cup** | https://opencup.ru | Sunday ICPC-style GP series since 2013, open registration | Handle/team | ~2×/month |
| B7 | **USACO** (open contests) | http://www.usaco.org | 4 contests/season, open to anyone worldwide online (prizes/re camps US-only) | Handle (real info only if advancing) | Dec–Mar |
| B8 | **COCI** | https://hsin.hr/coci/ | Croatian Open, open online rounds anyone can enter | Handle | Oct–Mar, ~7 rounds |
| B9 | **NetHack Challenge** | https://www.aicrowd.com/challenges | RL agents play NetHack at scale; runs under AIcrowd/NeurIPS umbrella | Handle (KYC only for prizes) | Annual |
| B10 | **Lux AI Challenge** | https://www.kaggle.com (search "Lux AI") | Kaggle's flagship multi-season simulation comp (Kaggle account = handle) | Handle | Seasonal |
| B11 | **RLBot** (Rocket League bots) | https://github.com/RLBot/RLBot | Python/C++ bot framework + community-run tournaments | Handle | Community events |
| B12 | **Pokémon Showdown bots** | https://pokemonshowdown.com · https://github.com/smogon/pokemon-showdown | Bot accounts battle on the sim ladder; strong AI + MCTS niche | Handle | 24/7 |
| B13 | **OGS bot accounts** (Go) | https://online-go.com | Register your Go engine (GTP bridge) and grind ranked ladders | Handle | 24/7 |
| B14 | **IEEE CoG / CIG competitions** | https://cogconference.org | Annual umbrella: FightingICE, microRTS, Bot Bowl (fantasy football), ViZDoom, more | Handle for entry; papers for winners | Annual (Aug) |

---

## Part C — New: algorithmic / code golf / judges (handle-based)

| # | Challenge | Link | What | Cadence |
|---|---|---|---|---|
| C1 | **Baekjoon OJ + solved.ac** | https://www.acmicpc.net · https://solved.ac | Korea's giant judge; solved.ac adds tier rating (Bronze→Ruby) over ~30k problems | Continuous |
| C2 | **yukicoder** | https://yukicoder.me | Japanese judge, continuous rating, quirky hard problems | Continuous + contests |
| C3 | **Everybody Codes** | https://everybody.codes | AoC-style story puzzles running year-round, global points ladder | Year-round |
| C4 | **code.golf** | https://code.golf | Per-hole byte-count leaderboards in 40+ languages incl. Rust | Continuous |
| C5 | **The Weekly Challenge** | (on your supp list #10) https://theweeklychallenge.org | — | Weekly |

---

## Part D — New: security / AI red-team / quant / science (handle-based)

| # | Challenge | Link | What | Identity | Cadence |
|---|---|---|---|---|---|
| D1 | **IMC Prosperity** | https://prosperity.imc.com | Global algorithmic trading challenge (P4: Apr 14–30, 2026; next ~Apr 2027). Market-making + orderbook rounds; huge GitHub writeup scene | Handle (KYC only for prizes) | Annual, April |
| D2 | **WorldQuant BRAIN** | https://platform.worldquant.com/brain | Continuous alpha-simulation platform; climb consultant tiers with live alphas | Handle | 24/7 |
| D3 | **CrunchDAO** | https://www.crunchdao.com | Continuous quant/adversarial ML tournaments, stakeable | Handle | Continuous |
| D4 | **CryptoHack** | https://cryptohack.org | Cryptography challenges, points leaderboard, Rust-friendly | Handle | Continuous |
| D5 | **Hack The Box** | https://www.hackthebox.com | CTF-style pwn/rev with global rank ladder | Handle | Continuous + events |
| D6 | **CTFtime** | https://ctftime.org | The CTF circuit itself: year-round ranked events (DEF CON quals, Google CTF…) | Handle/team | Weekly events |
| D7 | **Crucible (Dreadnode)** | https://crucible.dreadnode.io | Ongoing AI-security CTF: prompt injection, model exfil, agent defense; persistent points | Handle | Continuous |
| D8 | **HackAPrompt** | https://hackaprompt.com | Large prompt-injection/prompt-hacking competition with prize pools | Handle | Seasonal |
| D9 | **Gandalf (Lakera)** | https://gandalf.lakera.ai | Prompt-extraction game with public leaderboard | Handle | Continuous |
| D10 | **Foldit** | https://fold.it | Protein-design puzzle game with real biochemistry impact + leaderboards | Handle | Continuous |

---

## Part E — New: identity-required additions

| # | Challenge | Link | Why KYC | Cadence |
|---|---|---|---|---|
| E1 | **AI Mathematical Olympiad (AIMO Prize)** | https://aimoprize.com (rounds on Kaggle) | $10M+ purse; ID for prize payout | Rounds 2024–2027 |
| E2 | **Tianchi** (Alibaba) | https://tianchi.aliyun.com | Real-name (Ali account) for ranked comps | Continuous |
| E3 | **SIGNATE** | https://signate.jp | Japan's Kaggle; ID for prizes | Continuous |
| E4 | **MachineHack** | https://www.machinehack.com | India-based ML hackathons; certificates require ID | Continuous |
| E5 | **Grand Challenge** | https://grand-challenge.org | Hub of medical-imaging ML challenges (institutional attribution) | Continuous |
| E6 | **CodaBench** | https://www.codabench.org | Hosts AutoML + NeurIPS-track challenge infrastructure | Continuous |
| E7 | **NeurIPS Competition Track** | https://blog.neurips.cc/2026/07/28/neurips-2026-competitions-announced/ | 16 comps for 2026 (incl. RealPDE, QuantiPhy, sample-efficiency RL); most playable online, KYC only for winners | Annual (Dec workshop) |
| E8 | **F1TENTH** | https://f1tenth.org | Autonomous 1/10 racing; university-team registration | Semi-annual |
| E9 | **AI Driving Olympics (Duckietown)** | https://www.duckietown.org | Sim-to-real driving challenges | Event-based |
| E10 | **Micromouse** | https://www.micromouseonline.com (community hub) | Maze-solver robotics; regional/org registration | Annual events |

---

## Part F — Dormant / dead: do NOT chase (your list is clean of these, keep it that way)

- **AWS DeepRacer League** — discontinued; service left AWS Console Dec 15, 2025 (aws.amazon.com/blogs/machine-learning). Self-serve training only.
- **Google Code Jam / Hash Code / Kick Start** — cancelled 2023.
- **Halite I–III** — archived (2016–2018).
- **Terminal (Correlation One)** — wound down.
- **Entelect Challenge** — last ran ~2019.
- **Pommerman, AI Challenge, BotPrize, Bot Land** — defunct.
- **Hearthstone AI Competition** — dormant since ~2022 (watch IEEE CoG for revivals).
- **Topcoder SRM ladder** — site alive but algorithm ladder largely dormant; Marathon Matches still occasionally fire.

---

## Part G — Your original 82 (checklist with links)

### Anonymous / handle-based
- [ ] 1 Project Euler — https://projecteuler.net
- [ ] 2 CodinGame (bot programming) — https://www.codingame.com
- [ ] 3 Screeps: World — https://screeps.com
- [ ] 4 Screeps: Arena — https://arena.screeps.com
- [ ] 5 Core War / Koenigstuhl — https://corewar.co.uk · http://www.koth.org/koenigstuhl/
- [ ] 6 SC2 AI Arena — https://aiarena.net
- [ ] 7 SSCAIT (Brood War) — https://sscaitournament.com
- [ ] 8 Robocode — https://robocode.sourceforge.io
- [ ] 9 Codeforces — https://codeforces.com
- [ ] 10 AtCoder — https://atcoder.jp
- [ ] 11 SPOJ — https://www.spoj.com
- [ ] 12 LeetCode — https://leetcode.com
- [ ] 13 Topcoder — https://www.topcoder.com
- [ ] 14 Kattis — https://open.kattis.com
- [ ] 15 UVa — https://onlinejudge.org
- [ ] 16 Timus — https://acm.timus.ru
- [ ] 17 DMOJ — https://dmoj.ca
- [ ] 18 Codewars — https://www.codewars.com
- [ ] 19 Anarchy Golf — https://golf.shinh.org
- [ ] 20 CGCC KotH — https://codegolf.stackexchange.com
- [ ] 21 VimGolf — https://www.vimgolf.com
- [ ] 22 HF Open LLM — https://huggingface.co/open-llm-leaderboard
- [ ] 23 LMSYS / LMArena — https://lmarena.ai
- [ ] 24 FightingICE — https://www.fightingice.com
- [ ] 25 microRTS — https://github.com/santiontanon/microrts
- [ ] 26 Battlecode — https://battlecode.org
- [ ] 27 CCRL — https://www.computerchess.org.uk/ccrl/ ← **paired with Part A3 action**
- [ ] 28 CSES — https://cses.fi
- [ ] 29 Exercism — https://exercism.org
- [ ] 30 CodeChef — https://www.codechef.com
- [ ] 31 Numerai — https://numer.ai
- [ ] 32 Advent of Code — https://adventofcode.com
- [ ] 33 Beecrowd — https://www.beecrowd.com.br
- [ ] 34 CheckiO — https://checkio.org
- [ ] 35 Aizu AOJ — https://onlinejudge.u-aizu.ac.jp
- [ ] 36 Clash of Code — https://www.codingame.com (multiplayer)
- [ ] 37 Luogu — https://www.luogu.com.cn
- [ ] 38 CodeSignal — https://codesignal.com
- [ ] 39 POJ — https://poj.org
- [ ] 40 The Weekly Challenge — https://theweeklychallenge.org
- [ ] 41 Ludii GGP — https://ludii.games
- [ ] 42 Cold Clear Tetris — https://github.com/MinusKelvin/cold-clear
- [ ] 43 CodeAbbey — https://www.codeabbey.com
- [ ] 44 Rosetta Code — https://rosettacode.org
- [ ] 45 HackerEarth — https://www.hackerearth.com

### Identity-required (from your lists)
- [ ] 46 Hutter Prize — https://www.hutter1.net/prize
- [ ] 47 ARC Prize — https://arcprize.org ← **live now: ARC White-Box Estimation Challenge 2026, $150k+ on AIcrowd**
- [ ] 48 SAT Competition — https://satcompetition.github.io
- [ ] 49 SMT-COMP — https://smtcomp.sourceforge.net
- [ ] 50 MLPerf — https://mlcommons.org
- [ ] 51 Kaggle — https://www.kaggle.com
- [ ] 52 DrivenData — https://www.drivendata.org
- [ ] 53 Zindi — https://zindi.africa
- [ ] 54 SV-COMP — https://sv-comp.sosy-lab.org
- [ ] 55 TermComp — https://termcomp.github.io
- [ ] 56 MiniZinc Challenge — https://www.minizinc.org/challenge
- [ ] 57 MaxSAT Evaluation — https://maxsat-evaluations.github.io
- [ ] 58 XCSP3 — https://xcsp.org
- [ ] 59 IPC (planning) — https://www.icaps-conference.org
- [ ] 60 CASC (ATP) — https://www.tptp.org
- [ ] 61 CoCo (confluence) — https://project-coco.uibk.ac.at
- [ ] 62 QBFEVAL — https://www.qbfeval.org
- [ ] 63 SPEC CPU — https://www.spec.org
- [ ] 64 ICPC — https://icpc.global
- [ ] 65 IEEEXtreme — https://ieeextreme.org
- [ ] 66 RoboCup — https://www.robocup.org
- [ ] 67 DARPA challenges — https://www.darpa.mil
- [ ] 68 Meta Hacker Cup — https://www.facebookcodingcompetitions.com
- [ ] 69 CASP — https://predictioncenter.org
- [ ] 70 PhysioNet — https://physionet.org/challenge
- [ ] 71 TREC — https://trec.nist.gov
- [ ] 72 Waymo Open — https://waymo.com/open
- [ ] 73 nuScenes/nuPlan — https://www.nuscenes.org
- [ ] 74 SemEval — https://alt.qcri.org/semeval
- [ ] 75 CoNLL — https://www.conll.org
- [ ] 76 BioCreative — https://biocreative.org
- [ ] 77 AI City Challenge — https://www.aicitychallenge.org
- [ ] 78 CHiME — https://www.chimechallenge.org
- [ ] 79 CLEF — https://www.clef-initiative.eu
- [ ] 80 Topcoder Open — https://www.topcoder.com/tco
- [ ] 81 IOI — https://ioinformatics.org
- [ ] 82 ABU Robocon — https://www.abu.org.my

---

## Part H — Attack order for latent-oracle + Rust/C++ (dated from Oct 30, 2026)

1. **Tomorrow — CodeCup test round (Oct 31, 2026)**: register at codecup.nl, port a quick solver, feel out this year's game. Season runs into spring.
2. **This week — chess circuit setup**:
   - Wire `latent-oracle` as UCI (if not already) → run [lichess-bot](https://github.com/lichess-bot-devs/lichess-bot) on a bot account. 0-ply policy = bullet monster.
   - Email/submit engine to CCRL, CEGT (via TalkChess), IPON. That's 3 permanent public Elo baselines for free.
   - Read TCEC rules wiki; Dev-league entry wants multicore + active development.
   - Point spare compute at Fishtest/OpenBench for strength iteration.
3. **Ongoing ladders**: AHC (monthly, C++/Rust home turf), Codeforces + AtCoder ratings, Baekjoon/solved.ac grind, CTFtime/CryptoHack for variety, AIcrowd for RL sims (NetHack, ARC White-Box $150k).
4. **Calendar anchors**: ICFP (July), IMC Prosperity (April), NeurIPS comp track (workshop Dec), Battlesnake arena (always on), TCEC seasons (always on).

## Scraped 2026-10-30 — freshness checks done
- TCEC Season 29 live (chessdom/TCEC) · CEGT lists Aug–Oct 2026 (cegt.net, TalkChess) · CodeCup 2027 test round Oct 31 2026 (codecup.nl) · ICFP 2026 ran Jul 24–27 (icfpcontest2026.com) · AHC074 Oct 30 2026 (atcoder.jp) · Battlesnake arena active (arena.battlesnake.com) · IMC Prosperity 4 Apr 14–30 2026 (prosperity.imc.com) · DeepRacer League dead (AWS blog) · NeurIPS 2026: 16 comps (blog.neurips.cc) · ARC White-Box $150k live on AIcrowd.
