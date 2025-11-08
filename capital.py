# capital.py
# -----------------------------------------------------------------------------
# Minimal script that queries a single QA-style prompt against different models
# using ibm_watsonx_ai's ModelInference (for quick local verification).
# -----------------------------------------------------------------------------

import os
from dotenv import load_dotenv
from ibm_watsonx_ai import APIClient
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParametersMetaNames as GenParams

load_dotenv()

# NOTE: Credentials are a dict; APIClient consumes this directly.
CREDENTIALS = {
    "url": os.getenv("WATSONX_URL"),
    "apikey": os.getenv("WATSONX_APIKEY"),
}

PROJECT_ID = os.getenv("WATSONX_PROJECT_ID") or "skills-network"

client = APIClient(CREDENTIALS)

def generate_response(model_id: str, text: str) -> str:
    """
    Generate text from a foundation model.

    Args:
        model_id: watsonx.ai model identifier
        text: input prompt

    Returns:
        The generated_text string from the first result.
    """
    params = {
        GenParams.DECODING_METHOD: "greedy",
        GenParams.MAX_NEW_TOKENS: 100,
    }

    model = ModelInference(
        model_id=model_id,
        params=params,
        client=client,
        project_id=PROJECT_ID,
    )

    out = model.generate(text)
    return out["results"][0]["generated_text"]

if __name__ == "__main__":
    question = "What is the capital of Canada?"

    # Granite
    granite_id = "ibm/granite-3-3-8b-instruct"
    granite_text = f"Only reply with the answer. {question}"
    print("granite response is:", generate_response(granite_id, granite_text))

    # Llama (note: use the llama id variable when calling)
    llama_id = "meta-llama/llama-3-2-11b-vision-instruct"
    llama_text = (
        "<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n"
        "You are an expert assistant who provides concise and accurate answers.<|eot_id|>\n\n"
        "<|start_header_id|>user<|end_header_id|>\n"
        f"{question}<|eot_id|>\n\n"
        "<|start_header_id|>assistant<|end_header_id|>\n"
    )
    print("llama response is:", generate_response(llama_id, llama_text))