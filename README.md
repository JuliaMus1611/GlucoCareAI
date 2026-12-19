# GlucoCare AI

[Open the interactive synthetic demo](https://juliamus1611.github.io/GlucoCareAI/)

The web demo replays 27 steps across three fixed scenarios. Predictions and alarm states were computed in advance on a private server using the dashboard. Only rounded outputs and synthetic readings are embedded. No live inference, model files, personal input or ads. For the original Streamlit interface see the setup below.

An offline Streamlit demonstration of two LightGBM models using six five-minute glucose measurements. REG estimates a single value at +30 minutes. HIPO v2 Full estimates the probability of a new low-glucose episode within 30 minutes. Plotly separates observations from the single future point.

**Research and education only. No clinical validation. Never use for monitoring, diagnosis, treatment or emergency alerts.** The interface accepts only built-in synthetic scenarios.

## Local setup

Use a security-patched CPython 3.13 x64 on Windows. The lock selects specific Windows-compatible wheels including transitive dependencies. From the directory containing app.py in PowerShell, run

~~~powershell
py -3.13 -m venv ..\.venv
..\.venv\Scripts\python.exe -m pip install -r requirements.txt
..\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
~~~

Inference requires an authorized sibling directory ../local_models containing REG_900.txt, HIPO_v2_Full.txt, calibrator.json, frozen.json and SHA256.json. They are intentionally excluded. Without them the app shows a warning and stops. No automatic download. Keep code and hashes from a trusted source. Restart after any artifact change.

Choose a preset, advance the simulated clock in five-minute steps and reset to the first six observations. The app renders the history and aggregate research metrics. The inference module checks the pinned manifest and artifact hashes before loading native models, computes eligibility, calibrates the probability and replays cooldown.

## Evidence and scope

Historical TEST results include REG MAE 15.86 mg/dL and episode recall of 82.16% at 5–30 minutes, falling to 46.67% at 15–30 minutes. See the [model card](MODEL_CARD.md) for denominators and limitations.

[Source rights](LICENSE) · [Study credits and restrictions](DATA_LICENSES.md) · [Software notices](THIRD_PARTY_NOTICES.md)

The [MIT License](LICENSE) covers the original source and documentation only. Datasets, trained models and calibration files are excluded. This package is designed for local use. Do not expose the server or redistribute model artifacts. No training data, patient records or training scripts are supplied.
