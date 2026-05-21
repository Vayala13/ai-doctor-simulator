import os
import sys
from pathlib import Path

import yaml
from openai import OpenAI


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError("agent.yaml must be a mapping")
    return data


def build_system_prompt(cfg: dict) -> str:
    prompts = cfg.get("prompts") or {}
    system_prompt = prompts.get("system")
    if not system_prompt:
        raise ValueError("agent.yaml missing prompts.system")
    return str(system_prompt)


def build_greeting(cfg: dict) -> str:
    conversation = cfg.get("conversation") or {}
    greeting = conversation.get("greeting")
    if not greeting:
        return "Hi—I'm an AI doctor simulator. What brings you in today?"
    return str(greeting)


def main() -> int:
    config_path = Path(os.environ.get("AGENT_CONFIG", "agent.yaml")).expanduser().resolve()
    cfg = load_config(config_path)

    model_cfg = cfg.get("model") or {}
    model_name = str(model_cfg.get("name") or "gpt-4.1")

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set")

    system_prompt = build_system_prompt(cfg)

    messages: list[dict] = [{"role": "system", "content": system_prompt}]

    print(build_greeting(cfg))
    print("(Type /quit to exit)")

    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            return 0

        if not user_text:
            continue
        if user_text.lower() in {"/q", "/quit", "quit", "exit"}:
            print("Bye.")
            return 0

        messages.append({"role": "user", "content": user_text})

        resp = client.chat.completions.create(
            model=model_name,
            messages=messages,
            temperature=float((model_cfg.get("temperature") or 0.4)),
        )

        assistant_text = resp.choices[0].message.content or ""
        messages.append({"role": "assistant", "content": assistant_text})

        print(f"\nDoctor: {assistant_text}")


if __name__ == "__main__":
    raise SystemExit(main())
