from .prompts import *
from agent.llm_loader import *
from config_manager import *

import gc

class Agent():
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            raise RuntimeError("Agent not yet created")
        return cls._instance

    def dispose(self):
        self.llm.close()
        del self.llm
        self.llm = None
        gc.collect()

    def __init__(self):
        config_manager = ConfigManager()
        app_config = config_manager.load()
        model_path = app_config.model
        if model_path == "None": raise RuntimeError("Model not selected")

        self.max_tokens = app_config.context*2
        self.temperature = 0.1
        self.language = app_config.language

        llm_loader = LLM_LOADER()
        self.llm = llm_loader.initialize_model(model_path, app_config.context)

        self.solve_task_functions = {
            "CODE": self.solve_programing_task,
            "QUESTION": self.solve_qa_task,
            "ERROR": self.solve_error,
        }

    def _get_response(self,system_prompt: str, user_prompt: str) -> str:
        response = self.llm.create_chat_completion(
            messages=[
                {"role": "system",
                 "content": system_prompt},

                {"role": "user",
                 "content": user_prompt}
            ],
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        return response['choices'][0]['message']['content']

    def clasificate_task(self, task: str) -> str:
        response = self._get_response(get_qualification_prompt(), task)
        return response.split(" ")[0].strip()

    def solve_programing_task(self, task: str) -> str:
        response = self._get_response(get_code_generation_prompt(self.language), task)
        return self.extract_code_if_it_is(response)

    def solve_qa_task(self, task: str) -> str:
        response = self._get_response(get_qa_prompt(), task)
        return response

    def solve_error(self, task: str) -> str:
        return ""

    def solve_task(self, task: str) -> str:
        type = self.clasificate_task(task)
        print(type)
        print(task)
        if type in self.solve_task_functions:
            return self.solve_task_functions[type](task)
        return self.solve_error(task)

    def extract_code_if_it_is(self, response):
        start_tag = "[START_CODE]"
        end_tag = "[END_CODE]"

        if start_tag in response and end_tag in response:
            code_part = response.split(start_tag)[1]
            clean_code = code_part.split(end_tag)[0].strip()
            return clean_code
        else:
            return response


if __name__ == "__main__":
    agent = Agent()
    print(agent.solve_task("Напиши сортування бульбашкою"))