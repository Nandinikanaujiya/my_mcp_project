FROM python:3.11-slim

WORKDIR /app

RUN groupadd -r mcpuser && useradd -r -g mcpuser mcpuser \
    && mkdir -p /workspace && chown -R mcpuser:mcpuser /workspace

COPY MCP_PYPI/ ./MCP_PYPI/
RUN pip install --no-cache-dir ./MCP_PYPI

COPY CH-6_MCP_Docker/gateway.py ./gateway.py
RUN chown -R mcpuser:mcpuser /app

USER mcpuser

ENV AGENTIC_TERMINAL_ROOT=/workspace
ENV MCP_HOST=0.0.0.0
ENV MCP_PORT=8050

EXPOSE 8050

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8050/health')" || exit 1

CMD ["python", "gateway.py"]
