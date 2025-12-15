# Setup run local
## python
Create the Virtual Environment using `pip`
```sh
python -m venv .venv
```
or `uv`
```sh
uv venv .venv
```
Activate the Virtual Environment
```sh
source .venv/bin/activate
```
Install dependencies
```sh
pip install -r requirements.txt
```
or
```sh
uv sync
```
Run the development server
```sh
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
or
```sh
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```