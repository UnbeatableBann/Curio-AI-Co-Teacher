"""
ContextManager Module

This module defines a class-based, non-agentic AI system designed to manage 
classroom or learning session interactions. It integrates tools for generating 
quizzes and images, tracks contextual events (questions, topics, actions), 
and decides appropriate actions based on the evolving context.

Key Components:
- ContextManager: The core class that maintains conversation memory, 
  orchestrates decision-making, and manages context updates.
- Tools: 
    * QuizGenerator – Generates quizzes based on the current class context.
    * ImageGenerator – Generates visuals relevant to the class discussion.
- Context Tracking: Stores events such as questions, topics, and actions 
  for better decision-making and proactive preparation.
- Listening Workflow: Uses wake word detection, audio recording, and 
  orchestration to continuously listen for and act on commands.

How It Works:
1. Initialization:
   - The ContextManager is initialized with an LLM, an orchestrator, 
     a recorder, and a wakeword detector.
   - Tools for quizzes and images are registered with LangChain’s 
     zero-shot agent for reasoning.

2. Listening:
   - The system starts listening for a wake word.
   - Once activated, it captures user commands through the orchestrator.
   - Commands are passed to the decision-making engine.

3. Decision Making:
   - Based on the input or tracked context (e.g., questions, topics), 
     the system decides whether to generate a quiz, an image, or provide 
     an answer.
   - Memory is maintained across interactions for coherent context handling.

4. Context Tracking:
   - Events such as questions or topics are tracked and stored.
   - This enables proactive preparation (e.g., anticipating quizzes or 
     visuals for an upcoming topic).

5. Stopping:
   - The system can stop listening, finalize recordings, and preserve 
     the interaction summary.

Intended Use:
This system is designed to support interactive educational environments, 
where it can respond dynamically to student queries, prepare teaching 
resources, and anticipate future learning needs.
"""

import asyncio
from langchain.agents import Tool, initialize_agent
from langchain.memory import ConversationBufferMemory
from tools.quiz_tool.quiz_generator import quiz_generator_tool
from tools.images_tool.visual_generator import image_generator_tool

class ContextManager:
    def __init__(self, llm, orchestrator, recorder, wakeword):
        self.llm = llm
        self.orchestrator = orchestrator
        self.recorder = recorder
        self.wakeword = wakeword
        self.memory = ConversationBufferMemory()
        self.agent = self._initialize_agent()
        self.context = {}

    def _initialize_agent(self):
        tools = [
            Tool(
                name="QuizGenerator",
                func=quiz_generator_tool,
                description="Generate a quiz based on the class context."
            ),
            Tool(
                name="ImageGenerator",
                func=lambda query: asyncio.run(image_generator_tool(query)),
                description="Generate an image based on the class context."
            )
        ]
        return initialize_agent(tools, self.llm, agent="zero-shot-react-description", memory=self.memory, verbose=True)

    def update_context(self, key, value):
        self.context[key] = value

    def decide_and_act(self, input_text):
        try:
            print(f"Processing input: {input_text}")
            result = self.agent.run(input_text)
            print("Action result:", result)
        except Exception as e:
            print("Error in decision-making:", e)

    def start_listening(self):
        def on_command(text):
            print(f"Command recognized: {text}")
            self.decide_and_act(text)

        self.orchestrator.command_callback = on_command
        self.wakeword.start(callback=self.orchestrator.on_wake_word_detected)
        self.orchestrator.attach_wake_detector(self.wakeword)
        self.recorder.start()
        print("ContextManager is now listening...")

    def stop_listening(self):
        self.recorder.stop()
        self.recorder.close()
        self.wakeword.stop()
        result = self.orchestrator.stop_and_finalize(transcribe_full=True)
        print("Finalization result:", result)

    def track_context(self, event_type, event_details):
        """
        Track events in the class context.
        :param event_type: Type of event (e.g., 'question', 'topic', 'action').
        :param event_details: Details about the event.
        """
        if event_type not in self.context:
            self.context[event_type] = []
        self.context[event_type].append(event_details)
        print(f"Tracked {event_type}: {event_details}")

    def get_context_summary(self):
        """
        Provide a summary of the current class context.
        """
        return self.context

    def decide_action(self):
        """
        Analyze the current context and decide the next action.
        """
        if 'question' in self.context:
            last_question = self.context['question'][-1]
            print(f"Deciding action for question: {last_question}")
            self.decide_and_act(f"Answer the question: {last_question}")
        elif 'topic' in self.context:
            current_topic = self.context['topic'][-1]
            print(f"Preparing resources for topic: {current_topic}")
            self.decide_and_act(f"Generate resources for topic: {current_topic}")
        else:
            print("No specific action required at the moment.")

    def anticipate_future_needs(self):
        """
        Proactively prepare for future needs based on the current context.
        """
        if 'topic' in self.context:
            upcoming_topic = self.context['topic'][-1]
            print(f"Anticipating needs for upcoming topic: {upcoming_topic}")
            self.decide_and_act(f"Prepare quizzes and visuals for topic: {upcoming_topic}")
        else:
            print("No future needs to anticipate at the moment.")