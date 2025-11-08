# config.py
# -----------------------------------------------------------------------------
# Centralized configuration and generation parameters.
# Reads secrets from .env (gitignored).
# -----------------------------------------------------------------------------

import os
from dotenv import load_dotenv
from ibm_watsonx_ai.metanames import GenTextParametersMetaNames as GenParams

load_dotenv()

# Generation parameters
PARAMETERS = {
    GenParams.DECODING_METHOD: "greedy",
    GenParams.MAX_NEW_TOKENS: 256,
}

# watsonx credentials (do not include project_id here by design)
CREDENTIALS = {
    "url": os.getenv("WATSONX_URL"),
    "apikey": os.getenv("WATSONX_APIKEY"),
}

# Project (workspace) context
PROJECT_ID = os.getenv("WATSONX_PROJECT_ID") or "module3-build-gen-ai-apps"

# Model IDs (leave as-is; these can be swapped in .env if desired)
LLAMA3_MODEL_ID = "meta-llama/llama-3-2-11b-vision-instruct"
GRANITE_MODEL_ID = "ibm/granite-3-3-8b-instruct"
MIXTRAL_MODEL_ID = "mistralai/mistral-medium-2505"