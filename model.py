# model.py
# -----------------------------------------------------------------------------
# LangChain wiring for watsonx Chat models.
# Exposes three helpers:
#   llama3_response(system_prompt, user_prompt)
#   granite_response(system_prompt, user_prompt)
#   mixtral_response(system_prompt, user_prompt)
# Returns a dict produced by the JsonOutputParser.
# -----------------------------------------------------------------------------

from typing import Dict, Any
from pydantic import BaseModel, Field
from ibm_watsonx_ai import APIClient
from langchain_ibm import ChatWatsonx
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

from config import (
    CREDENTIALS,
    PARAMETERS,
    LLAMA3_MODEL_ID,
    GRANITE_MODEL_ID,
    MIXTRAL_MODEL_ID,
    PROJECT_ID,
)

# --------------------------
# Pydantic schema for output
# --------------------------
class AIResponse(BaseModel):
    summary: str = Field(description="Summary of the user's message")
    sentiment: str = Field(description="Sentiment score from 0 (negative) to 100 (positive)")
    catergory: str = Field(description="Category of the inquery (e.g., billing, technichal, general)")
    response: str = Field(description="Recommended action for the support rep")

# Shared client and parser
client = APIClient(CREDENTIALS)
json_parser = JsonOutputParser(pydantic_object=AIResponse)

def initialize_model(model_id: str) -> ChatWatsonx:
    """Instantiate a ChatWatsonx model bound to our shared client and project."""
    return ChatWatsonx(
        model_id=model_id,
        params=PARAMETERS,
        client=client,
        project_id=PROJECT_ID,
    )

def get_ai_response(model: ChatWatsonx, template: PromptTemplate, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
    """
    Run a (template -> model -> parser) LCEL chain and return parsed JSON (as dict).
    """
    chain = template | model | json_parser
    return chain.invoke(
        {
            "system_prompt": system_prompt,
            "user_prompt": user_prompt,
            "format_prompt": json_parser.get_format_instructions(),
        }
    )

# Initialize models once
llama3_chat = initialize_model(LLAMA3_MODEL_ID)
granite_chat = initialize_model(GRANITE_MODEL_ID)
mixtral_chat = initialize_model(MIXTRAL_MODEL_ID)

# Prompt templates (minimally corrected to be valid strings)
llama3_template = PromptTemplate(
    template=(
        "<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n"
        "{system_prompt}\n{format_prompt}<|eot_id|>\n\n"
        "<|start_header_id|>user<|end_header_id|>\n"
        "{user_prompt}<|eot_id|>\n\n"
        "<|start_header_id|>assistant<|end_header_id|>\n"
    ),
    input_variables=["system_prompt", "format_prompt", "user_prompt"],
)

granite_template = PromptTemplate(
    template=(
        "<|system|>{system_prompt}\n{format_prompt}\n"
        "<|user|>{user_prompt}\n<|assistant|>"
    ),
    input_variables=["system_prompt", "format_prompt", "user_prompt"],
)

mixtral_template = PromptTemplate(
    template=(
        "<s>[INST]\n{system_prompt}\n{format_prompt}\n{user_prompt}\n[/INST]"
    ),
    input_variables=["system_prompt", "format_prompt", "user_prompt"],
)

# Public helpers
def llama3_response(system_prompt: str, user_prompt: str) -> Dict[str, Any]:
    """Call Llama 3 chat and return parsed JSON dict."""
    return get_ai_response(llama3_chat, llama3_template, system_prompt, user_prompt)

def granite_response(system_prompt: str, user_prompt: str) -> Dict[str, Any]:
    """Call Granite chat and return parsed JSON dict."""
    return get_ai_response(granite_chat, granite_template, system_prompt, user_prompt)

def mixtral_response(system_prompt: str, user_prompt: str) -> Dict[str, Any]:
    """Call Mixtral chat and return parsed JSON dict."""
    return get_ai_response(mixtral_chat, mixtral_template, system_prompt, user_prompt)