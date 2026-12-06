# RedFlag Radar on Streamlit

Lender Early-Warning Score (LEWS) dashboard for bank and NBFC credit officers.
FSAFA Working with AI project, IIM Ranchi.

## What is in this folder

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit app that hosts the dashboard and adds a sidebar with downloads |
| `dashboard/RedFlag_Radar_Dashboard.html` | The full dashboard: scoring engine, data, guided tour, FSAFA Wizard |
| `data/RedFlag_Radar_Data_and_Calculations.xlsx` | Dataset and every calculation, offered as a download |
| `requirements.txt` | Python packages (Streamlit only) |
| `.streamlit/config.toml` | Dark navy theme matching the dashboard |

## Run it on your laptop

```bash
pip install -r requirements.txt
streamlit run app.py
```

It opens at http://localhost:8501.

## Put it online (free, about 10 minutes)

1. Create a free GitHub account if you do not have one, then create a new **public** repository, for example `redflag-radar`.
2. On the repository page choose **Add file > Upload files** and drag in everything from this folder, keeping the `dashboard`, `data` and `.streamlit` folders. (`.streamlit` is a hidden folder on Mac; press Cmd + Shift + . in Finder to see it. If it is left out the app still works, with Streamlit's default colours around the dashboard.)
3. Go to https://share.streamlit.io, sign in with GitHub and choose **Create app**.
4. Pick the repository, branch `main`, main file `app.py`, and optionally choose a custom subdomain such as `redflag-radar`.
5. Press **Deploy**. After a minute or two you get a public link like `https://redflag-radar.streamlit.app` to share with the professor.

## Good to know

- Anyone with the link can use it without a login. Each visitor signs in to the dashboard with a display name and a role.
- Decisions, uploads and the audit trail are saved in each visitor's own browser, so two people on two laptops do not see each other's decisions. To demonstrate maker-checker, use one browser and sign in under two names.
- The FSAFA Wizard answers from its built-in knowledge of the model on Streamlit. Its live AI answers and the AI analyst tab need the claude.ai version of the dashboard.
- Free Streamlit apps go to sleep after a few days without visitors. Opening the link wakes them up within about a minute.
