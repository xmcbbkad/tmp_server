from __future__ import annotations

import hashlib
from typing import Any

from flask import Flask, jsonify, request

app = Flask(__name__)


# Demo data source. Replace this with a real script store when available.
SCRIPT_STORE: dict[str, str] = {
    "demo_script": """
    Bob walked into the room and greeted Betty.
    Betty ignored Bob and turned to Alice.
    Alice asked Charlie to close the window.
    """,
    "xxx": """
    Bob is a kind boy who often helps others.
    Betty is a mean girl who likes causing trouble.
    Bob and Betty argue in front of Tom.
    """,
}


def extract_characters_from_script(script_text: str) -> list[dict[str, str]]:
    """
    Placeholder character extraction.
    A production version should call an LLM or a script analysis pipeline.
    """
    candidates: dict[str, str] = {}
    for raw_token in script_text.replace("\n", " ").split():
        token = raw_token.strip(".,!?;:()[]{}\"'")
        if token and token[0].isupper() and token.isalpha():
            candidates.setdefault(
                token,
                f"{token} is a character mentioned in the script.",
            )

    return [
        {"name": name, "description": description}
        for name, description in sorted(candidates.items())
    ]


def build_profile_prompt(name: str, description: str) -> str:
    return (
        f"Create a detailed visual portrait of {name}. "
        f"Character description: {description}. "
        "Include age impression, hairstyle, clothing, body shape, facial expression, "
        "and cinematic lighting."
    )


def generate_image_url(prompt: str) -> str:
    """
    Placeholder image generation.
    A production version should call a real image model and return its output URL.
    """
    digest = hashlib.md5(prompt.encode("utf-8")).hexdigest()
    return f"https://example.com/generated/{digest}.jpg"


def bad_request(message: str):
    return jsonify({"error": message}), 400


@app.post("/extract_character")
def extract_character():
    payload = request.get_json(silent=True) or {}
    script_id = payload.get("scrpit_id") or payload.get("script_id")
    if not script_id:
        return bad_request("`scrpit_id` is required.")

    script_text = SCRIPT_STORE.get(script_id)
    if script_text is None:
        return jsonify({"error": f"script_id `{script_id}` not found."}), 404

    characters = extract_characters_from_script(script_text)
    return jsonify({"characters": characters})


@app.post("/generate_profile_prompt")
def generate_profile_prompt():
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")
    description = payload.get("description") or payload.get("descripton")
    if not name:
        return bad_request("`name` is required.")
    if not description:
        return bad_request("`description` is required.")

    prompt = build_profile_prompt(name=name, description=description)
    return jsonify({"prompt": prompt})


@app.post("/generate_img")
def generate_img():
    payload = request.get_json(silent=True) or {}
    prompt = payload.get("prompt")
    if not prompt:
        return bad_request("`prompt` is required.")

    img_url = generate_image_url(prompt)
    return jsonify({"img_url": img_url})


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.errorhandler(405)
def handle_method_not_allowed(_: Any):
    return jsonify({"error": "method not allowed"}), 405


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=2222, debug=True)
