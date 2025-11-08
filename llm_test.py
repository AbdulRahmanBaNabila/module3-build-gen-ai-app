# llm_test.py
# -----------------------------------------------------------------------------
# Quick sanity runner that calls all three model helpers and prints responses.
# -----------------------------------------------------------------------------

from model import llama3_response, granite_response, mixtral_response

def call_all_models(system_prompt: str, user_prompt: str) -> None:
    llama_result = llama3_response(system_prompt, user_prompt)
    granite_result = granite_response(system_prompt, user_prompt)
    mixtral_result = mixtral_response(system_prompt, user_prompt)

    print("Llama3 Response:\n", llama_result.get("response"))
    print("\nGranite Response:\n", granite_result.get("response"))
    print("\nMixtral Response:\n", mixtral_result.get("response"))

if __name__ == "__main__":
    system_prompt = "You are a helpful assistant who provides concise and accurate answers."
    user_prompt = "What is the capital of Canada? Also tell me a cool fact about it as well."
    call_all_models(system_prompt, user_prompt)
