"""
AI Service - Mock AI responses for the learning platform.
Simulates OpenAI-style responses for chat tutoring and quiz explanations.
Replace with real OpenAI API calls when an API key is available.
"""

import random


class AIService:
    """Mock AI service that provides intelligent-seeming responses."""

    def __init__(self):
        self.greeting_responses = [
            "Hello! I'm your AI learning assistant. How can I help you today?",
            "Hi there! Ready to learn something new? Ask me anything!",
            "Welcome! I'm here to help you on your learning journey. What would you like to know?",
        ]

        # Topic-specific knowledge base for chat responses
        self.knowledge_base = {
            "python": [
                "Python is a versatile, high-level programming language known for its readability. Key concepts include:\n\n"
                "• **Variables**: Store data using `x = 10` or `name = 'Alice'`\n"
                "• **Data Types**: int, float, str, list, dict, tuple, set\n"
                "• **Control Flow**: if/elif/else, for loops, while loops\n"
                "• **Functions**: Define reusable code with `def my_function():`\n\n"
                "Would you like me to explain any of these in more detail?",

                "Here's a quick Python tip! 🐍\n\n"
                "List comprehensions are a powerful way to create lists:\n"
                "```python\n# Instead of:\nsquares = []\nfor x in range(10):\n    squares.append(x**2)\n\n"
                "# Use:\nsquares = [x**2 for x in range(10)]\n```\n\n"
                "They're more concise and often faster!",
            ],
            "javascript": [
                "JavaScript is the language of the web! Here are the essentials:\n\n"
                "• **Variables**: Use `let` and `const` (avoid `var`)\n"
                "• **Functions**: Regular functions, arrow functions `() => {}`\n"
                "• **DOM Manipulation**: `document.querySelector()`, event listeners\n"
                "• **Async/Await**: Handle promises elegantly\n\n"
                "What specific JavaScript topic interests you?",
            ],
            "cybersecurity": [
                "Cybersecurity is all about protecting systems and data. Key areas:\n\n"
                "🔒 **Network Security**: Firewalls, IDS/IPS, VPNs\n"
                "🔑 **Cryptography**: Encryption (AES, RSA), hashing (SHA-256)\n"
                "🛡️ **Ethical Hacking**: Penetration testing, vulnerability assessment\n"
                "📋 **Compliance**: GDPR, HIPAA, ISO 27001\n\n"
                "The CIA Triad (Confidentiality, Integrity, Availability) is the foundation of all cybersecurity!",
            ],
            "ai": [
                "Artificial Intelligence is transforming every industry! Here's an overview:\n\n"
                "🧠 **Machine Learning**: Algorithms that learn from data\n"
                "• Supervised Learning: Classification, Regression\n"
                "• Unsupervised Learning: Clustering, Dimensionality Reduction\n"
                "• Reinforcement Learning: Learning through rewards\n\n"
                "🤖 **Deep Learning**: Neural networks with multiple layers\n"
                "📝 **NLP**: Understanding and generating human language\n"
                "👁️ **Computer Vision**: Image recognition and analysis\n\n"
                "Want to dive deeper into any of these areas?",
            ],
            "data science": [
                "Data Science combines statistics, programming, and domain knowledge:\n\n"
                "📊 **Key Tools**: Python (Pandas, NumPy), R, SQL\n"
                "📈 **Visualization**: Matplotlib, Seaborn, Plotly\n"
                "🔍 **Process**: Collect → Clean → Explore → Model → Communicate\n\n"
                "The most important skill? Asking the right questions about your data!",
            ],
        }

        self.general_responses = [
            "That's a great question! Let me break it down for you:\n\n"
            "The key to understanding this concept is to start with the fundamentals and build up. "
            "I'd recommend:\n"
            "1. Review the relevant module materials\n"
            "2. Practice with small examples\n"
            "3. Try to explain it in your own words\n\n"
            "Would you like me to provide a specific example?",

            "Great thinking! Here's how I'd approach this:\n\n"
            "Start by identifying what you already know about the topic, then focus on the gaps. "
            "Breaking complex problems into smaller pieces is a proven learning strategy.\n\n"
            "Let me know if you'd like more detail on any specific aspect!",

            "Excellent question! 🎯\n\n"
            "This is a concept that many students find challenging at first, but becomes clear with practice. "
            "The key insight is that theory and practice go hand-in-hand.\n\n"
            "Try working through the exercises in the current module, and don't hesitate to ask if you get stuck!",
        ]

    def get_chat_response(self, message, user_context=None):
        """Generate a mock AI response based on the user's message."""
        message_lower = message.lower().strip()

        # Check for greetings
        if any(word in message_lower for word in ["hello", "hi", "hey", "help"]):
            return random.choice(self.greeting_responses)

        # Check for topic-specific queries
        for topic, responses in self.knowledge_base.items():
            if topic in message_lower:
                return random.choice(responses)

        # Check for specific question types
        if any(word in message_lower for word in ["what is", "what are", "explain", "define"]):
            return (
                "Let me explain that for you! 📚\n\n"
                "This is an important concept in your learning journey. "
                "Here's a simplified explanation:\n\n"
                f"Based on your question about '{message[:50]}...', the key points are:\n"
                "• Start with the basic definition and context\n"
                "• Understand how it relates to what you've already learned\n"
                "• Practice applying it with real examples\n\n"
                "Check the related module for detailed explanations and examples!"
            )

        if any(word in message_lower for word in ["how to", "how do", "how can"]):
            return (
                "Here's a step-by-step approach! 🚀\n\n"
                "1. **Understand the goal**: What exactly are you trying to achieve?\n"
                "2. **Break it down**: Divide the problem into smaller, manageable steps\n"
                "3. **Research**: Look at examples and documentation\n"
                "4. **Practice**: Try it yourself with a simple example first\n"
                "5. **Iterate**: Refine your approach based on results\n\n"
                "Would you like me to walk through a specific example?"
            )

        if any(word in message_lower for word in ["error", "bug", "wrong", "fix", "issue"]):
            return (
                "Let's debug this together! 🔍\n\n"
                "Common troubleshooting steps:\n"
                "1. **Read the error message carefully** - it usually tells you what's wrong\n"
                "2. **Check your syntax** - missing brackets, semicolons, or typos\n"
                "3. **Print/log intermediate values** - understand what your code is doing\n"
                "4. **Simplify** - isolate the problematic part\n"
                "5. **Search** - someone has likely encountered this before\n\n"
                "Can you share the specific error you're seeing?"
            )

        # Default response
        return random.choice(self.general_responses)

    def get_quiz_explanation(self, question, options, correct_answer, user_answer):
        """Generate an explanation for a quiz answer."""
        correct_text = options[correct_answer]
        user_text = options[user_answer] if user_answer < len(options) else "Unknown"

        if user_answer == correct_answer:
            return (
                f"✅ **Correct!** Great job!\n\n"
                f"**'{correct_text}'** is the right answer. "
                f"This shows a solid understanding of the concept. "
                f"Keep up the excellent work! 🌟"
            )
        else:
            return (
                f"❌ **Not quite!** The correct answer is **'{correct_text}'**.\n\n"
                f"You selected '{user_text}'. Here's why the correct answer is better:\n\n"
                f"The question asked: *\"{question}\"*\n\n"
                f"**'{correct_text}'** is correct because it directly addresses the core concept "
                f"being tested. Review the module materials for a deeper understanding.\n\n"
                f"💡 **Tip**: Focus on understanding the 'why' behind each answer, "
                f"not just memorizing facts. This will help you in similar questions!"
            )

    def get_course_summary(self, course_title, course_description):
        """Generate a brief AI summary for a course."""
        return (
            f"📘 **{course_title}**\n\n"
            f"{course_description}\n\n"
            f"This course is designed to build your skills progressively. "
            f"Complete each module and quiz to earn XP and track your mastery!"
        )
