import os
from openai import OpenAI, APIError, AuthenticationError, APIConnectionError
from config.settings import settings
from core.personality import SYSTEM_PROMPTS
from core.tools import TOOLS, tool_dictionary
from core.error import error
from config.logger import logger
import json

client = OpenAI(api_key=settings.openrouter_api_key, base_url=settings.openrouter_base_url)

if os.path.exists("conversation.json"):
    with open("conversation.json", "r", encoding="utf-8", errors="replace") as f:
        conversation = json.load(f)
else:
    conversation = [{"role": "system", "content": SYSTEM_PROMPTS}]


def ask_llm(message: str) -> str:
    try:
        working_copy = conversation + [{"role": "user", "content": message}]
        response = client.chat.completions.create(
            model=settings.ai_model, messages=working_copy, tools=TOOLS
        )
        if not response or not response.choices:
            logger.error("the first request got an answer, but with no usable response")
            return error()
        msg = response.choices[0].message

        attempts = 0
        while msg.tool_calls and attempts < 6:
            call = msg.tool_calls[0]
            tool_name = call.function.name
            args = json.loads(call.function.arguments)
            func = tool_dictionary[tool_name]
            result = func(**args)
            working_copy.append(msg.model_dump())
            working_copy.append({"role": "tool", "tool_call_id": call.id, "content": result})

            response = client.chat.completions.create(
                model=settings.ai_model, messages=working_copy, tools=TOOLS
            )
            if not response or not response.choices:
                logger.error(
                    f"after running the tool {tool_name}, the model's next answer was empty"
                )
                return error()
            attempts += 1

            msg = response.choices[0].message

        reply = msg.content

        if not reply:
            logger.error("the model's final reply had no text")
            return error()
        conversation[:] = working_copy + [{"role": "assistant", "content": reply}]
        with open("conversation.json", "w") as f:
            json.dump(conversation, f)
        return reply

    except (APIError, AuthenticationError, APIConnectionError) as err:
        logger.error(err)
        return error()
