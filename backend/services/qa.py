import os
import threading
from collections.abc import Callable
from typing import Any


MAX_CONTEXT_CHARS = 100_000
MAX_QUESTION_CHARS = 1_000
DEFAULT_QA_MODEL = "deepset/xlm-roberta-base-squad2"


class QAInputError(ValueError):
    pass


class QAServiceError(RuntimeError):
    pass


class ContextQuestionAnswerer:
    def __init__(
        self,
        model_name: str | None = None,
        pipeline_factory: Callable[[str], Callable[..., dict[str, Any]]] | None = None,
    ):
        self.model_name = model_name or os.environ.get("QA_MODEL_NAME", DEFAULT_QA_MODEL)
        self._pipeline_factory = pipeline_factory
        self._pipeline: Callable[..., dict[str, Any]] | None = None
        self._load_lock = threading.Lock()

    def answer(self, context: str, question: str) -> dict[str, str | float]:
        context = self._validate("Контекст", context, MAX_CONTEXT_CHARS)
        question = self._validate("Асуулт", question, MAX_QUESTION_CHARS)

        qa_pipeline = self._get_pipeline()
        try:
            result = qa_pipeline(
                question=question,
                context=context,
                handle_impossible_answer=True,
                max_seq_len=384,
                doc_stride=128,
            )
        except (OSError, RuntimeError, ValueError) as exc:
            raise QAServiceError(f"Асуулт-хариултын загвар ажиллуулахад алдаа гарлаа: {exc}") from exc

        answer = result.get("answer")
        score = result.get("score")
        if not isinstance(answer, str) or not isinstance(score, (int, float)):
            raise QAServiceError("Асуулт-хариултын загвараас буруу хариу ирлээ.")

        return {"answer": answer, "confidence": float(score)}

    def _get_pipeline(self) -> Callable[..., dict[str, Any]]:
        if self._pipeline is None:
            with self._load_lock:
                if self._pipeline is None:
                    try:
                        if self._pipeline_factory is not None:
                            self._pipeline = self._pipeline_factory(self.model_name)
                        else:
                            from transformers import pipeline

                            self._pipeline = pipeline(
                                "question-answering",
                                model=self.model_name,
                                tokenizer=self.model_name,
                                device=-1,
                            )
                    except (ImportError, OSError, RuntimeError, TypeError, ValueError) as exc:
                        raise QAServiceError(
                            f"Асуулт-хариултын загварыг ачаалж чадсангүй: {exc}"
                        ) from exc
        return self._pipeline

    @staticmethod
    def _validate(name: str, value: str, max_length: int) -> str:
        if not isinstance(value, str) or not value.strip():
            raise QAInputError(f"{name} хоосон байна.")
        value = value.strip()
        if len(value) > max_length:
            raise QAInputError(f"{name} {max_length:,} тэмдэгтээс урт байж болохгүй.")
        return value
