FROM agrigorev/zoomcamp-model:2025
WORKDIR /code
COPY pyproject.toml .
RUN python - <<'PY'
import tomllib, subprocess, sys
with open('pyproject.toml', 'rb') as f:
    pyproject = tomllib.load(f)
deps = pyproject.get('project', {}).get('dependencies', [])
if deps:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--no-cache-dir', *deps])
PY
# Install runtime deps explicitly
RUN python -m pip install --no-cache-dir scikit-learn==1.6.1 fastapi "uvicorn[standard]"
COPY app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]


