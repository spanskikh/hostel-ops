FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml README.md CHANGELOG.md ./
COPY src/ ./src/
COPY docs/ ./docs/
COPY scripts/ ./scripts/
COPY .github/ ./.github/

RUN pip install --no-cache-dir . \
    && useradd --create-home --shell /bin/bash appuser \
    && mkdir -p /app/data /app/logs \
    && chown -R appuser:appuser /app

USER appuser

CMD ["python", "-m", "hostel_ops.server"]
