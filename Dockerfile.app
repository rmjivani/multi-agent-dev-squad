FROM docker:cli AS dockercli
FROM python:3.11-slim
COPY --from=dockercli /usr/local/bin/docker /usr/local/bin/docker
WORKDIR /app
COPY pyproject.toml .
COPY src src
COPY tests tests
RUN pip install --no-cache-dir openai "pydantic>=2" streamlit python-dotenv pytest
CMD ["python", "-m", "streamlit", "run", "src/app.py", "--server.address=0.0.0.0"]
