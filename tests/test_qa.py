import unittest

from qa import ContextQuestionAnswerer, MAX_CONTEXT_CHARS, QAInputError


class ContextQuestionAnswererTests(unittest.TestCase):
    def test_answer_uses_question_and_context_and_returns_confidence(self):
        calls = []

        def fake_pipeline(**kwargs):
            calls.append(kwargs)
            return {"answer": "Улаанбаатар", "score": 0.91, "start": 10, "end": 20}

        answerer = ContextQuestionAnswerer(
            pipeline_factory=lambda model_name: fake_pipeline
        )

        result = answerer.answer(
            "Монгол Улсын нийслэл нь Улаанбаатар хот юм.",
            "Монгол Улсын нийслэл юу вэ?",
        )

        self.assertEqual(result, {"answer": "Улаанбаатар", "confidence": 0.91})
        self.assertEqual(calls[0]["question"], "Монгол Улсын нийслэл юу вэ?")
        self.assertEqual(calls[0]["context"], "Монгол Улсын нийслэл нь Улаанбаатар хот юм.")

    def test_rejects_empty_question_and_oversized_context(self):
        answerer = ContextQuestionAnswerer(pipeline_factory=lambda _: lambda **__: {})

        with self.assertRaises(QAInputError):
            answerer.answer("Контекст байна.", " ")

        with self.assertRaises(QAInputError):
            answerer.answer("x" * (MAX_CONTEXT_CHARS + 1), "Асуулт?")


if __name__ == "__main__":
    unittest.main()
