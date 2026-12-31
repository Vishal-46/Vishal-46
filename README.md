<img src="assets/hero.svg" width="100%" alt="A ship with a straw hat on its sail, at sunset. Vishal N, B.Tech AI and Data Science, from Kanyakumari, where three seas meet.">

<p align="center">
  <a href="https://vishal-46.github.io/Vishal-Portfolio/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/vishaln24/">LinkedIn</a> ·
  <a href="mailto:vishalmurugan006@gmail.com">Email</a> ·
  <a href="https://x.com/Vishal2446">X</a>
</p>

Final-year student with honors in Data Centred Technologies and Cloud Computing. I build data pipelines and dashboards, train models, and then poke at LLMs to find out where they break. My hometown is where three seas meet, so the pirate thing was never really a choice.

### Know your pirate

<img src="assets/wanted.svg" width="100%" alt="Wanted poster and character sheet. Devil Fruit: Data-Data Fruit. Observation Haki: LLM evaluation. Armament Haki: data pipelines. Conqueror's Haki: public speaking at Toastmasters. Weakness: kanji and books.">

### Same letter, different bytes

These pairs look identical to you. To a language model, the second one can be a completely different input. So I tested mT5, umT5 and ByT5 on Tamil and Japanese to see if they'd notice.

<img src="assets/unicode.svg" width="100%" alt="The same letter stored two ways. The Japanese letter ga takes 3 bytes in NFC and 6 in NFD. The Tamil letter ko takes 6 bytes in NFC and 9 in NFD.">

Most of them did. mT5 with its original tokenizer quietly repairs the text first. In every other setup, switching to NFD made a topic classifier change its answer on **12–19%** of the affected sentences. The one clear accuracy hit was ByT5 on Japanese, down from **80.9% to 70.6%**, without changing a single visible letter.

The fix is one line: `unicodedata.normalize("NFC", text)`. **[Read the full study →](https://github.com/Vishal-46/Normalization-on-LLMs)**

### A year at sea

<img src="assets/stats.svg" width="100%" alt="My GitHub stats for the last 12 months: contributions, streaks, a square for every day, busiest weekdays and main languages. Rebuilt daily.">

<img src="assets/log.svg" width="100%" alt="Captain's log: my five latest commits across public repos. Rebuilt daily.">

### Bounties collected

<p align="center">
  <a href="https://github.com/Vishal-46/Pulse"><img src="assets/projects/pulse.svg" width="49%" alt="Pulse: streaming pipeline for NSE stock market data, built with Kafka and PySpark"></a>
  <a href="https://github.com/Vishal-46/Gen_AI"><img src="assets/projects/youtube-tutor.svg" width="49%" alt="YouTube Tutor: RAG app that answers questions about a video, built with LangChain and FAISS"></a>
  <a href="https://github.com/Vishal-46/Dataset-analyser"><img src="assets/projects/dataset-analyser.svg" width="49%" alt="Dataset Analyser: quality checks, charts and a first model, built with Streamlit and scikit-learn"></a>
  <a href="https://github.com/Vishal-46/HEPZIBA"><img src="assets/projects/hepziba.svg" width="49%" alt="Hepziba: chest clinic platform, built with Node.js and PostgreSQL"></a>
  <a href="https://github.com/Vishal-46/CNN"><img src="assets/projects/cnn.svg" width="49%" alt="Happy or Sad: my first CNN, an image classifier built with TensorFlow and Keras"></a>
  <a href="https://github.com/Vishal-46/StudioNotebook"><img src="assets/projects/studio-notebook.svg" width="49%" alt="Studio Notebook: sketches and notes for people who design spaces, built with FastAPI and SQLAlchemy"></a>
</p>

### The voyage

<img src="assets/voyage.svg" width="100%" alt="Sea chart of my experience: StudAI, UI/UX and AI intern, 2025. Toastmasters, VP Education, 2025 to 2026. Scopio, co-founder and COO, 2025 to 2026. Now: LLM research on NFC vs NFD. Next: master's research proposal.">

<details>
<summary><b>Open the treasure chest</b></summary>
<br>

- **The ship that sailed and docked.** At Scopio, our EdTech startup, I ran operations for a team of 10 and built the backend and database. We reached 350 students and institutions before closing in 2026.
- **The bin that sorts your trash.** Our team built a sensor-based waste bin with Arduino for the Smart India Hackathon and won a seed grant from the college.
- **The crew I look after.** I'm IT lead at Byte-Bash-Blitz, a student tech community of 54.
- **The treasure I guarded.** I was Treasurer at Toastmasters while also being VP Education. All the gold was accounted for.
- **The next island.** I'm studying model optimization and evaluation, and writing a research proposal for my master's thesis.
- **The side quest.** I make 3D scenes in Blender.

</details>

### In the hold

<img src="assets/skills.svg" width="100%" alt="Skills. LLMs: evaluation, RAG, fine-tuning, LangChain. Machine learning: PyTorch, TensorFlow, scikit-learn, neural networks. Data: Python, SQL, PySpark, Kafka, Pandas, Plotly, Power BI. Backend: FastAPI, Node.js, PostgreSQL, Docker.">

### Off duty

Usually reading, and usually Nietzsche.

<img src="assets/quote.svg" width="100%" alt="He who has a why to live can bear almost any how. Friedrich Nietzsche">

<sub>Every image is drawn by <a href="scripts/">scripts in this repo</a>. The stats and log use live GitHub data and refresh every morning. The bounty is my last 12 months of contributions × 10,000 berries.</sub>
