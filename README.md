## How to dockerize your local LLM

- Create .env file
    ```
    # --- Postgres ---
    POSTGRES_USER=aiuser
    POSTGRES_PASSWORD=aipass
    POSTGRES_DB=aichat
    POSTGRES_PORT=5432
    
    # --- Ollama ---
    OLLAMA_PORT=11434
    OLLAMA_MODEL=llama3
    
    # --- API ---
    API_PORT=8000
    DATABASE_URL=postgresql+asyncpg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:${POSTGRES_PORT}/${POSTGRES_DB}
    OLLAMA_URL=http://ollama:${OLLAMA_PORT}
    ```
- Execute command `docker compose up --build`
- To rebuild execute `docker compose down` and rerun step 2
- Delete `/data` subfolders to clear persistent container data if needed
