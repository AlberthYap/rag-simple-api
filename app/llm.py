from transformers import AutoTokenizer, AutoModelForCausalLM
import logging
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

try:
    logger.info(f"Loading LLM model: {settings.llm_model}")

    tokenizer = AutoTokenizer.from_pretrained(settings.llm_model)
    model = AutoModelForCausalLM.from_pretrained(settings.llm_model)

    logger.info("LLM loaded successfully.")

except Exception as e:
    logger.exception(f"Failed to load model: {settings.llm_model}")
    raise RuntimeError(
        f"Critical error: Unable to load LLM model '{settings.llm_model}'"
    ) from e


def generate_answer(prompt: str, max_tokens: int = 200) -> str:
    inputs = tokenizer(prompt, return_tensors="pt")

    outputs = model.generate(
        **inputs,
        max_new_tokens=max_tokens,
        do_sample=False
    )

    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

    if generated_text.startswith(prompt):
        generated_text = generated_text[len(prompt):]

    return generated_text.strip()
