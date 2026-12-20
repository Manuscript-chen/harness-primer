from lab.tools import tools, get_time
from lab.llm import client, MODEL


class Agent:
    def __init__(self):
        self.messages = []

    def call_model(self, messages):
        return client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
        ).choices[0].message

    def execute_tool(self, tool_name, arguments):
        if tool_name == "get_time":
            return get_time()
        raise ValueError(f"未知工具: {tool_name}")

    def handle_tool_call(self, msg):
        self.messages.append(msg)
        for call in msg.tool_calls:
            print(f"  🔧 模型要求调用: {call.function.name}({call.function.arguments})")
            result = self.execute_tool(call.function.name, call.function.arguments)
            print(f"  📥 工具返回: {result}")
            self.messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result,
            })
        return self.call_model(self.messages)

    def chat(self, text):
        self.messages.append({"role": "user", "content": text})
        msg = self.call_model(self.messages)
        if msg.tool_calls:
            msg = self.handle_tool_call(msg)
        reply = msg.content
        self.messages.append({"role": "assistant", "content": reply})
        return reply

    def run(self):
        while True:
            text = input("\n你: ")
            if text == "exit":
                break
            print(f"\n模型: {self.chat(text)}")
