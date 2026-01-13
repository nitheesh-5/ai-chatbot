from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from model_loader import load_flan_base, load_flan_large
from intents import detect_intent
from rag import build_context
from prompt import BASE_PROMPT, INTENT_PROMPTS
from rules import local_fallback_reply

import uuid
import logging

# -------------------------------------------------
# App & Logging
# -------------------------------------------------

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# -------------------------------------------------
# Request model
# -------------------------------------------------

class ChatRequest(BaseModel):
    message: str
    model: str = "flan-base"

# -------------------------------------------------
# Chat endpoint
# -------------------------------------------------

@app.post("/chat/stream")
def chat_stream(req: ChatRequest):
    request_id = str(uuid.uuid4())[:8]

    logging.info(f"[{request_id}] Incoming request")
    logging.info(f"[{request_id}] Message: {req.message}")
    logging.info(f"[{request_id}] Model selected: {req.model}")

    # ---- Intent detection ----
    intent = detect_intent(req.message)
    logging.info(f"[{request_id}] Detected intent: {intent}")

    # ---- RAG context ----
    context = build_context(intent)
    logging.info(f"[{request_id}] Context length: {len(context)}")

    # ---- Prompt construction (NO triple quotes) ----
    prompt = (
        BASE_PROMPT.strip()
        + "\n\n"
        + INTENT_PROMPTS[intent].strip()
        + "\n\nContext:\n"
        + context.strip()
        + "\n\nUser:\n"
        + req.message.strip()
    )

    # -------------------------------------------------
    # Generator (stream-safe)
    # -------------------------------------------------
    def generate():
        try:
            yield "🤖 Thinking...\n"

            # 🔒 FINAL SAFETY GUARD
            if len(prompt) > 3000:
                logging.warning(
                    f"[{request_id}] Prompt too large, forcing fallback"
                )
                yield local_fallback_reply(req.message)
                return

            # ---- Model selection ----
            if req.model == "flan-large":
                logging.info(f"[{request_id}] Using model: FLAN-LARGE")
                llm = load_flan_large()
            else:
                logging.info(f"[{request_id}] Using model: FLAN-BASE")
                llm = load_flan_base()

            logging.info(f"[{request_id}] AI generation started")

            # ---- Generate once (FLAN-safe) ----
            result = llm(
                prompt,
                max_new_tokens=120,
                do_sample=False
            )

            text = result[0]["generated_text"]

            # ---- Simulated streaming ----
            for i in range(0, len(text), 25):
                yield text[i:i + 25]

            logging.info(f"[{request_id}] AI generation completed")

        except Exception as e:
            logging.error(f"[{request_id}] AI FAILED → fallback triggered")
            logging.error(f"[{request_id}] Error: {str(e)}")

            yield local_fallback_reply(req.message)

    return StreamingResponse(generate(), media_type="text/plain")
