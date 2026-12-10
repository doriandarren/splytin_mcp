import os
from helpers.helper_file import HelperFile


class PythonLangchainGitignore:

    def invoke(self, full_path):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path)

        content = r'''# ------------------------------------
# Python
# ------------------------------------
__pycache__/
*.py[cod]
*$py.class
*py.class
*.so

# ------------------------------------
# Virtual Environments
# ------------------------------------
.venv/
venv/
env/
ENV/
.ENV/
.virtualenv/
.python-version

# ------------------------------------
# Distribution / Packaging
# ------------------------------------
build/
dist/
*.egg-info/
.eggs/
*.egg
pip-wheel-metadata/
wheelhouse/
MANIFEST
develop-eggs/
downloads/
sdist/
wheels/
parts/

# ------------------------------------
# Unit Tests / Coverage
# ------------------------------------
.pytest_cache/
.coverage
.coverage.*
htmlcov/
coverage.xml
nosetests.xml
*.cover
*.py,cover
.tox/
.nox/
.hypothesis/
test-results/

# ------------------------------------
# Type Checking / Linting
# ------------------------------------
.mypy_cache/
.dmypy.json
dmypy.json
.pyright/
.ruff_cache/
.pytype/
.pyre/
pyrightconfig.json

# ------------------------------------
# PyInstaller
# ------------------------------------
*.manifest
*.spec

# ------------------------------------
# Logs / Temporary Files
# ------------------------------------
logs/
tmp/
temp/
*.log
*.tmp
*.temp
*.bak
*.swp
*.swo
*.old
*.pid

# ------------------------------------
# Environment / Secrets
# ------------------------------------
.env
.env.*
*.env
!.env.example
!.env.template
!.env.sample
secrets/
credentials.json
service-account.json
*.pem
*.key
*.p12
*.pfx

# ------------------------------------
# IDEs / Editors
# ------------------------------------
.vscode/
.idea/
*.iml
*.sublime-project
*.sublime-workspace
.history/
.spyderproject
.spyproject
.ropeproject/

# ------------------------------------
# macOS
# ------------------------------------
.DS_Store
.AppleDouble
.LSOverride
._*
.Spotlight-V100/
.Trashes/

# ------------------------------------
# Windows
# ------------------------------------
Thumbs.db
ehthumbs.db
desktop.ini
$RECYCLE.BIN/

# ------------------------------------
# Linux
# ------------------------------------
*~

# ------------------------------------
# Jupyter Notebook / IPython
# ------------------------------------
.ipynb_checkpoints/
.ipython/
profile_default/
ipython_config.py

# ------------------------------------
# Local Databases
# ------------------------------------
*.sqlite
*.sqlite3
*.sqlite3-journal
*.db
*.db-journal
*.db-shm
*.db-wal

# ------------------------------------
# Django
# ------------------------------------
db.sqlite3
db.sqlite3-journal
local_settings.py
staticfiles/
media/

# ------------------------------------
# Flask
# ------------------------------------
instance/
.webassets-cache/

# ------------------------------------
# FastAPI / Uvicorn
# ------------------------------------
uvicorn.log
gunicorn.log
gunicorn.pid

# ------------------------------------
# Celery
# ------------------------------------
celerybeat-schedule
celerybeat-schedule.*
celerybeat.pid

# ------------------------------------
# Streamlit
# ------------------------------------
.streamlit/secrets.toml

# ------------------------------------
# AI / Ollama / LLM
# ------------------------------------
.ollama/
*.gguf
*.ggml
*.safetensors
*.onnx
*.pt
*.pth
*.ckpt
*.tflite
*.h5
*.hdf5

# ------------------------------------
# Hugging Face / Transformers
# ------------------------------------
.cache/huggingface/
huggingface_cache/
transformers_cache/
model_cache/
model_weights/

# ------------------------------------
# LangChain / LangGraph
# ------------------------------------
.langchain/
.langgraph_api/
.langgraph/
history/
histories/
chat_history/
conversation_history/
checkpoints/

# ------------------------------------
# MCP - Local Configuration
# ------------------------------------
.mcp.local.json
mcp.local.json
.mcp-cache/
mcp_logs/

# ------------------------------------
# Machine Learning / Data Science
# ------------------------------------
runs/
wandb/
mlruns/
lightning_logs/
tensorboard/
training_outputs/
experiments/
datasets_cache/

# ------------------------------------
# Vector Databases / Embeddings
# ------------------------------------
chroma_db/
chroma_data/
faiss_index/
qdrant_storage/
vector_store/
vectorstore/
embeddings_cache/

# ------------------------------------
# Generated Files / Cache
# ------------------------------------
_generated/
generated/
outputs/
output/
.cache/
cache/
backups/
exports/

# ------------------------------------
# Project Storage
# ------------------------------------
**/storage/*
!**/storage/.gitkeep

# ------------------------------------
# Pygame
# ------------------------------------
*.sav
*.save
*.dat
pygame_cache/
game_saves/
screenshots/

# ------------------------------------
# Archives / Local Backups
# ------------------------------------
*.backup
*.dump


# ==================================================
# AI MEMORY
# ==================================================
src/storage/memory.db
src/storage/memory.db-journal
src/storage/memory.db-wal
src/storage/memory.db-shm
*.sqlite3
*.sqlite3-journal
*.sqlite3-wal
*.sqlite3-shm
main/storage/cli_history


# ------------------------------------
# Keep Essential Project Files
# ------------------------------------
!AGENT.md
!AGENTS.md
!README.md
!readme.md
!todo.md
!requirements.txt
!pyproject.toml
!pyrightconfig.json
!uv.lock
!poetry.lock
!Pipfile
!Pipfile.lock
!.gitkeep
!.gitignore
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=".gitignore",
            content=content
        )