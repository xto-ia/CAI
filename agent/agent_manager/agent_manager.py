from agent import *
from config_manager import ConfigManager
from .clipboard_reader import *
from .notification_system import *

import threading
import time
import gc


class AgentManager():
    def __init__(self):
        self.agent = None

        self.last_request_time = 0
        self.timer = None
        self.is_initialized = False
        self.is_initializing = False

        self.is_thinking = False

        self.config_manager = ConfigManager()
        self.clip = NativeTextReader()
        self.notification_system = NotificationSystem()

        self.max_agent_life_time = self.config_manager.load().life_time

    def to_ask(self):
        self.is_thinking = True
        if self.timer != None:
            self.timer.cancel()
            self.timer = None

        self.notification_system.start_process_msg()

        task = self.clip.read()
        #print(task)

        if not self.is_initialized:
            self.initialize_agent()

        if task == "":
            self.notification_system.error_msg()
            return
        self.last_task = task

        self.get_ansver(task)

        self.last_request_time = time.time()
        self.is_thinking = False

        self.timer = threading.Timer(self.max_agent_life_time, self.free_up_memory)
        self.timer.daemon = True
        self.timer.start()

    def get_ansver(self, task):
        decision = self.agent.solve_task(task)
        if decision == "":
            self.notification_system.error_msg()
            return
        self.clip.copy(decision)
        self.notification_system.success_msg()

    def destroy_data(self):
        app_setings = self.config_manager.load()
        if app_setings.always_active_check and self.last_request_time != -1:
            return
        if self.agent == None:
            return
        self.agent.dispose()
        del self.agent
        self.agent = None
        self.is_initialized = False
        #self.clip.close()

    def free_up_memory(self):
        if time.time() - self.last_request_time >= self.max_agent_life_time:
            self.destroy_data()
        else:
            add_time = self.last_request_time + self.max_agent_life_time - time.time()
            self.timer = threading.Timer(add_time, self.free_up_memory)
            self.timer.daemon = True
            self.timer.start()

    def forced_stop(self, play_sound = True):
        if not self.is_initialized:
            return
        self.timer.cancel()
        self.timer = None
        gc.collect()
        self.last_request_time = -1
        self.free_up_memory()
        if play_sound:
            self.notification_system.success_msg()

    def initialize_agent(self):
        if self.is_initializing:
            return
        if self.is_initialized:
            self.forced_stop(False)
        self.is_initializing = True

        if not self.is_thinking:
            self.notification_system.start_process_msg()

        self.last_request_time = time.time()
        self.agent = Agent()
        self.max_agent_life_time = self.config_manager.load().life_time

        if not self.is_thinking:
            self.timer = threading.Timer(self.max_agent_life_time, self.free_up_memory)
            self.timer.daemon = True
            self.timer.start()

            self.notification_system.success_msg()

        self.is_initializing = False
        self.is_initialized = True