"""Small testable interview state machine. Only the feedback is LLM-generated."""
from dataclasses import dataclass, field
import random

QUESTIONS = [
    ('What is a large language model, and why can it produce incorrect answers?', 'How would you design a process to check AI-extracted revenue figures before using them in an accounting report?'),
    ('What is retrieval-augmented generation (RAG)?', 'How could an accounting team use RAG to answer questions about its internal policies without blindly trusting the output?'),
    ('What is the difference between probabilistic AI and deterministic business rules?', 'How would you combine AI and business rules in an invoice-processing workflow?'),
    ('What is prompt injection?', 'How would you protect an AI assistant that reads supplier emails and has access to payment tools?'),
    ('What is the difference between prompt engineering and context engineering?', 'How would you improve the context given to an AI that extracts financial metrics from annual reports?'),
    ('What are embeddings, and what are they used for?', 'How could semantic search help an accountant find relevant documents, and what could go wrong?'),
]

@dataclass
class Interview:
    questions: tuple = field(default_factory=lambda: random.choice(QUESTIONS))
    answers: list = field(default_factory=list)
    feedback: str = ''

    @property
    def current_question(self):
        return self.questions[len(self.answers)] if len(self.answers) < 2 else None

    def answer(self, text):
        if self.current_question is None:
            raise ValueError('Both questions have already been answered.')
        if not text.strip():
            raise ValueError('Enter an answer before continuing.')
        self.answers.append(text.strip())

    def evaluate(self, evaluator):
        if len(self.answers) != 2:
            raise ValueError('Feedback is available only after both answers.')
        result = evaluator(list(zip(self.questions, self.answers)))
        if not isinstance(result, str) or not result.strip():
            raise ValueError('The API returned no usable feedback.')
        self.feedback = result.strip()
        return self.feedback

    def transcript(self):
        if not self.feedback:
            raise ValueError('Complete the interview and feedback first.')
        turns = ['# AI Job Interview — Website version']
        for i, (q, a) in enumerate(zip(self.questions, self.answers), 1):
            turns.extend([f'## Question {i}', q, '**Candidate:**', a])
        turns.extend(['## AI feedback', self.feedback])
        return '\n\n'.join(turns) + '\n'
