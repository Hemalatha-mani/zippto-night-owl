# Live dashboard link : https://zippto-night-owl-jdapmkaaxhhbvgndc8pmox.streamlit.app/

# Report link : https://drive.google.com/file/d/1WAqvN2r3XqW7cqCETGCzb-aEkEJBypLX/view?usp=sharing

# Zippto Night Owl: India AI Open Round 2

Question: are late-night orders making or losing money?
Answer: losing. Night orders lose about Rs 22 (Rs 34 after refunds) each.

Dataset: https://github.com/neeraj0786/aiopen-r2-datasets/releases/download/v1/zippto_night_owl_v1.zip
Unzip it into a `data/` folder, then run in order:

1. 01_data_cleaning.ipynb: cleaning, writes orders_clean.csv
2. 02_unit_economics.ipynb: margin by hour band and city
3. 03_experiment.ipynb: free delivery vs control
4. 05_twelve_questions.ipynb: the 12 questions (SQL)
5. 04_dashboard_data.py then app.py: Streamlit dashboard

Dashboard: https://zippto-night-owl-jdapmkaaxhhbvgndc8pmox.streamlit.app/

Report: https://drive.google.com/file/d/1WAqvN2r3XqW7cqCETGCzb-aEkEJBypLX/view?usp=sharing

CFO memo: https://drive.google.com/file/d/1AutUD7cYzFGUhTvbtW908vcgysiUm3Ux/view?usp=sharing
