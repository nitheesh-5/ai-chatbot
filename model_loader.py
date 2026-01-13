from functools import lru_cache
from transformers import pipeline

@lru_cache(maxsize=1)
def load_flan_base():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-base"
    )

@lru_cache(maxsize=1)
def load_flan_large():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-large"
    )
