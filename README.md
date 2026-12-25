<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/hero.svg" alt="Giáp Minh Hiển, AI engineer in training: LLM applications, evaluation and a backend foundation." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/hi%E1%BB%83n-gi%C3%A1p-85b0a63a0"><img height="40" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/btn-linkedin.svg" alt="LinkedIn" /></a>
  <a href="mailto:giaphien1008@gmail.com"><img height="40" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/btn-email.svg" alt="Email" /></a>
  <a href="https://github.com/wickyhien18?tab=repositories"><img height="40" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/btn-repos.svg" alt="Repositories" /></a>
  <br />
  <!-- UPDATE: location and availability line -->
  <sub>Hanoi, Vietnam · Open to AI Engineer internships and junior roles</sub>
</p>

## About

I started with backend engineering to understand how real applications are built: APIs, authentication, databases and caching. I now apply that foundation to AI systems: retrieval-grounded answer engines, tool-using agents and evaluation harnesses.

I care less about demos than about behaviour I can measure: relevance cut-offs set from data, tests that run offline, and honest reporting of results, including negative ones. I use AI coding assistants, and I treat their output as unverified until tests, reference implementations or measurements confirm it.

- **Focus:** LLM applications, evaluation, backend engineering
- **Education:** B.Sc. Information Technology, University of Transport and Communications (UTC), Hanoi, 2023-2027
- **Location:** Hanoi, Vietnam
- **Open to:** AI Engineer internships and junior roles

<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/pillars.svg" alt="Focus areas. AI systems: RAG, agents and citation-grounded answers. Evaluation: tests, leakage checks and honest results. Backend foundation: APIs, auth, databases and caching." />
</p>

## Current run

<!-- UPDATE: change MAP_NODES in build/generate_assets.py, run the script, and keep this alt text in sync -->
<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/map.svg" alt="Roadmap, no dates. Cleared: backend foundation, LLM apps, evaluation. In progress: ML foundations (Python, linear algebra, probability). Ahead, in order: 1 first AI role (intern or trainee); 2 ship and monitor (Docker, CI/CD, deploy, logs), the shared base for both paths; 3 MLOps (experiment tracking, data and model versions); optional DevOps branch (infrastructure as code, Kubernetes). Goal: AI / ML Engineer, MLOps, then specialise in platform, models or product." />
</p>

<img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/divider.svg" alt="" />

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://github.com/wickyhien18/AI-Powered-Search-Engine"><img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/card-wire-search.svg" alt="Wire Search: a Perplexity-style answer engine with live web search, numbered sources and clickable [n] citations. Key result: relevance cut-off (0.20) set from 82 measured results. Python, FastAPI, Next.js, Redis, Groq, Tavily." /></a>
    </td>
    <td width="50%" valign="top" align="center">
      <a href="https://github.com/wickyhien18/Vietnamese-Handwriting-OCR"><img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/card-handwriting-ocr.svg" alt="Handwriting OCR and diacritic correction: team project, Nov 2026, I own the evaluation. Key result: diacritics are only 11.3% of OCR errors, so the corrector made CER worse (12.27% to 13.72%), reported as a negative result. Python, PyTorch, CTC, Colab." /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://github.com/wickyhien18/FullStack_Pharmacy"><img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/card-pharmacy-wicky.svg" alt="Pharmacy Wicky: full-stack pharmacy platform with 40+ REST endpoints, JWT and RBAC, VNPAY payments. Key result: Redis cache-aside cut average API response time by 84%. Node.js, Express, PostgreSQL, Prisma, Redis, React." /></a>
    </td>
    <td width="50%" valign="top" align="center">
      <!-- UPDATE: work-in-progress status -->
      <a href="https://github.com/wickyhien18/AI-Agent-Secretary"><img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/card-ai-agent-secretary.svg" alt="AI Agent Secretary: a LangGraph assistant for a small pharmacy (fake SQLite data). Every write needs user approval and key rules are enforced in code. An evaluation harness grades 34 tasks on the final database state. Work in progress. Python, LangGraph, SQLite, Gemini." /></a>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/wickyhien18/ai-invoice-accounting"><img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/card-ai-invoice-accounting.svg" alt="AI Invoice Accounting: team project, AI-assisted invoice data entry for accountants. My part: the OCR stage that reads invoices. Python, FastAPI, PaddleOCR, React." /></a>
</p>

### Project details

<details>
<summary><b>Wire Search</b>: how it works and what was measured</summary>
<br />

A question goes to live web search, an LLM writes the answer from numbered sources, and every claim carries a clickable `[n]` citation. Follow-up questions are rewritten into standalone queries. It began as a hybrid-retrieval RAG system over a news archive and was rebuilt around web search.

- Calibrated the relevance cut-off from data: across 82 measured results, junk pages scored at most 0.059 and relevant ones at least 0.323, so a 0.20 threshold removes junk before it reaches the LLM.
- Rate limiter in Redis, one atomic Lua script, protecting the free-tier search quota.
- Offline test suite with mocked search, LLM and Redis, run in GitHub Actions.

`Python` `FastAPI` `Next.js` `LangChain` `Groq` `Tavily` `Redis` `Qdrant`

</details>

<details>
<summary><b>Handwriting OCR + diacritic correction</b>: evaluation design and a negative result</summary>
<br />

A team of three, started as a university machine-learning project (submitted Nov 2026). A CRNN-CTC model reads a handwritten line, then a corrector fixes diacritics. The research question: how much does the correction step reduce OCR errors, and when does it make them worse? My part is the evaluation: data splits, leakage control, metrics and a real-handwriting test set.

- Splitting by page left about 96% of validation and test lines overlapping the training text. Splitting by passage reduced that to 0.2% and 2.1%.
- Diacritic errors are only 11.3% of character errors, so even a perfect corrector gains at most 1.53 CER points. The actual corrector increased validation CER from 12.27% to 13.72%. Reported as a negative result, with its caveats, in the repo.

`Python` `PyTorch` `CTC` `scikit-learn` `Google Colab`

</details>

<details>
<summary><b>Pharmacy Wicky</b>: backend architecture, performance and security</summary>
<br />

A full-stack pharmacy e-commerce platform, and the project where I learned to ship backend software end to end.

- 40+ REST endpoints in a layered architecture (repository, service, controller, route).
- Replaced N+1 Prisma queries with raw SQL (`JOIN`, `JSON_AGG`, window functions).
- Redis cache-aside on product data cut average API response time by 84%.
- Short-lived JWT access tokens with HttpOnly refresh cookies, token revocation, Google OAuth and role-based access control (admin, staff, customer).
- VNPAY payment integration with signature verification, and a full order lifecycle: create, cancel or return, admin approval.

`Node.js` `Express` `PostgreSQL` `Prisma` `Redis` `React` `Tailwind CSS`

</details>

<details>
<summary><b>AI Agent Secretary</b> and <b>AI Invoice Accounting</b></summary>
<br />

**AI Agent Secretary** is an operations assistant for a small pharmacy, built on LangGraph. Staff and admins ask about stock, expiry and sales, and can ask it to draft purchase orders or adjust stock. Every write needs the user's approval, and role checks, quantity checks and a medical-advice guard run in code, not only in the prompt. It runs on a fake database. _Work in progress._

**AI Invoice Accounting** is a team project: AI-assisted invoice data entry for accountants. I work on the OCR stage that reads invoices.

</details>

<img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/divider.svg" alt="" />

## Toolkit

<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/toolkit.svg" alt="Toolkit. LLM apps: RAG, agents, LangChain, LangGraph, Qdrant, Chroma, prompting. ML and evaluation: PyTorch, scikit-learn, CRNN-CTC, PaddleOCR, evaluation. Backend: FastAPI, Express, REST, JWT and RBAC, layered architecture. Data: PostgreSQL, Prisma, Redis, SQLite. Frontend: React, Next.js, Tailwind. Tooling: Git, GitHub Actions, Docker, Postman, Supabase. Languages: Python, JavaScript, TypeScript (basic), SQL." />
</p>

## Off the clock

I play roguelikes and deckbuilders. The odd one out is The Farmer Was Replaced, a game where you automate a farm by writing code.

<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/games.svg" alt="Games I play: Balatro (poker roguelike), Slay the Spire (deckbuilder), Darkest Dungeon (gothic turn-based RPG), Risk of Rain 2 (co-op roguelike shooter), Megabonk (3D survivors-like), Tiny Rogues (action roguelike), Absolum (beat 'em up roguelite), Clover Pit (slot-machine roguelike)." />
</p>

<img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/divider.svg" alt="" />

<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/wickyhien18/wickyhien18@main/assets/footer.svg" alt="GG. Start another run. Thanks for reading." />
</p>
