import unittest
from interview import Interview
from unittest.mock import patch, Mock
from gemini import evaluate_answers

class InterviewTests(unittest.TestCase):
    def test_two_turns_and_feedback(self):
        session = Interview(('Q1', 'Q2'))
        self.assertEqual(session.current_question, 'Q1')
        with self.assertRaises(ValueError):
            session.evaluate(lambda _: 'feedback')
        with self.assertRaises(ValueError):
            session.answer('  ')
        session.answer('A1')
        self.assertEqual(session.current_question, 'Q2')
        with self.assertRaises(ValueError):
            session.evaluate(lambda _: 'feedback')
        session.answer('A2')
        self.assertIsNone(session.current_question)
        with self.assertRaises(ValueError):
            session.answer('A3')
        session.evaluate(lambda pairs: 'Mock feedback' if pairs == [('Q1','A1'),('Q2','A2')] else '')
        for text in ['Q1','A1','Q2','A2','Mock feedback']:
            self.assertIn(text, session.transcript())

    def test_retry_preserves_answers(self):
        session = Interview(('Q1', 'Q2'))
        session.answer('A1'); session.answer('A2')
        def fail(_):
            raise RuntimeError('quota')
        with self.assertRaises(RuntimeError):
            session.evaluate(fail)
        self.assertEqual(session.answers, ['A1', 'A2'])
        self.assertEqual(session.feedback, '')
        session.evaluate(lambda _: 'retry worked')
        self.assertEqual(session.feedback, 'retry worked')

    @patch('gemini.requests.post')
    def test_gemini_request_mocked(self, post):
        post.return_value = Mock(status_code=200, ok=True)
        post.return_value.json.return_value = {'candidates':[{'content':{'parts':[{'text':'Feedback'}]}}]}
        self.assertEqual(evaluate_answers([('Q1','A1'),('Q2','A2')], 'test-key', 'gemini-2.5-flash'), 'Feedback')
        self.assertEqual(post.call_args.kwargs['headers']['x-goog-api-key'], 'test-key')
        post.return_value.status_code = 429
        with self.assertRaisesRegex(RuntimeError, 'quota'):
            evaluate_answers([], 'test-key', 'gemini-2.5-flash')

if __name__ == '__main__':
    unittest.main()
